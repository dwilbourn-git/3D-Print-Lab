#!/usr/bin/env python3
"""Linear-elastic FEA of a printed part with layer-aware (transversely isotropic) material.

  fea.py PART.stl CASES.json [--filament NAME | --material PLA] [--edge 1.5] [--order 2]
         [--target 0.5] [--out results.json] [--save-util util.npz]

The part must be oriented as printed: CASES.json "build_axis" (default "z") is the
direction the layers stack. Units mm, N, MPa.

CASES.json:
{
  "build_axis": "z",
  "cases": [
    {"name": "sat_on", "desc": "400 N spread over the top face",
     "loads": [{"select": {"frac": [[0,0,0.95],[1,1,1]], "normal": [0,0,1]}, "force": [0,0,-400]}],
     "fixed": [{"select": {"frac": [[0,0,0],[1,1,0.05]]}, "dofs": "xyz"}],
     "cyclic": 0.6},
    {"name": "drop", "drop": {"mass_kg": 0.11, "height_m": 1.0},
     "loads": [{"select": {"box": [[20,0,40],[40,20,50]]}, "force": [-1,0,-1]}],
     "fixed": [{"select": {"frac": [[0,0,0],[1,1,0.02]]}}]}
  ]
}
Selectors pick boundary facets whose centroid lies in "box" (mm) or "frac" (0-1 of the bounding box),
optionally with outward normal within "angle" degrees (default 30) of "normal".
"fixed" dofs default "xyz". "springs": [{"select":..., "k": 0.01, "dofs": "z"}] (N/mm per mm2) support
a face elastically. A case with no fixed dofs gets a tiny grounding stiffness: use it for self-equilibrated loads (forces sum to zero) or spring-supported faces.
"drop": force direction comes from "loads"; magnitude from the energy method (F = sqrt(2 E k)).
"cyclic": fraction of the static load repeated daily; triggers a fatigue estimate.

Judged metric: p99.9 utilisation (volume-weighted 99.9th percentile), because peaks at sharp
corners and load points are mesh singularities. Peak is reported for information.
Needs: trimesh, scikit-fem, pyamg, pytetwild, scipy. P2 meshes of ~1M dofs need ~6 GB RAM.
"""
import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np
import scipy.sparse as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "lib"))
from printlab import profile as pf  # noqa: E402
from printlab.materials import props  # noqa: E402

VO = [(0, 0), (1, 1), (2, 2), (1, 2), (0, 2), (0, 1)]
AXES = {"x": 0, "y": 1, "z": 2}
MODES = ["along layers (tension)", "layer peel", "interlayer shear"]


def stiffness(mat, axis):
    """6x6 Voigt stiffness, local 3 = build axis, rotated to global."""
    Ep, Et, nup, Gt = mat["E"], mat["E_T"], mat["nu"], mat["G_T"]
    nutp = nup * 0.9
    S = np.zeros((6, 6))
    Gp = Ep / (2 * (1 + nup))
    S[0, 0] = S[1, 1] = 1 / Ep
    S[2, 2] = 1 / Et
    S[0, 1] = S[1, 0] = -nup / Ep
    S[0, 2] = S[2, 0] = S[1, 2] = S[2, 1] = -nutp / Et
    S[3, 3] = S[4, 4] = 1 / Gt
    S[5, 5] = 1 / Gp
    C = np.linalg.inv(S)
    perm = {0: [1, 2, 0], 1: [2, 0, 1], 2: [0, 1, 2]}[axis]

    def gi(a, b):
        a, b = perm[a], perm[b]
        return VO.index((min(a, b), max(a, b)))

    Cg = np.zeros((6, 6))
    for i, (a, b) in enumerate(VO):
        for j, (c, d) in enumerate(VO):
            Cg[gi(a, b), gi(c, d)] = C[i, j]
    return Cg


def voigt(e):
    return [e[0, 0], e[1, 1], e[2, 2], 2 * e[1, 2], 2 * e[0, 2], 2 * e[0, 1]]


def utilisation(sig, axis, mat):
    a = axis
    p, q = [i for i in range(3) if i != a]
    sh = {(1, 2): 3, (0, 2): 4, (0, 1): 5}
    spp, sqq, spq = sig[p], sig[q], sig[sh[(p, q)]]
    s1 = (spp + sqq) / 2 + np.sqrt(((spp - sqq) / 2) ** 2 + spq ** 2)
    sb = sig[a]
    tau = np.sqrt(sig[sh[tuple(sorted((a, p)))]] ** 2 + sig[sh[tuple(sorted((a, q)))]] ** 2)
    return np.stack([np.maximum(s1, 0) / mat["S_L"], np.maximum(sb, 0) / mat["S_T"], tau / mat["S_S"]])


def wpct(u, w, q):
    o = np.argsort(u)
    cw = np.cumsum(w[o])
    return float(u[o][min(np.searchsorted(cw, q * cw[-1]), len(u) - 1)])


def tet_mesh(stl, edge):
    import os
    import pytetwild
    import trimesh
    tm = trimesh.load(os.path.abspath(stl), force="mesh")
    diag = float(np.linalg.norm(tm.extents))
    import tempfile
    cwd = os.getcwd()
    with tempfile.TemporaryDirectory() as tmp:  # tetwild drops scratch files in the working folder
        os.chdir(tmp)
        try:
            v, c = pytetwild.tetrahedralize(np.asarray(tm.vertices, float), np.asarray(tm.faces, np.int32),
                                            edge_length_fac=edge / diag, optimize=True)[:2]
        finally:
            os.chdir(cwd)
    a, b, cc, d = (v[c[:, i]] for i in range(4))
    vol = np.einsum("ij,ij->i", np.cross(b - a, cc - a), d - a)
    c = c.copy()
    neg = vol < 0
    c[neg, 0], c[neg, 1] = c[neg, 1].copy(), c[neg, 0].copy()
    return v, c, tm.bounds


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("part")
    ap.add_argument("cases")
    ap.add_argument("--filament")
    ap.add_argument("--material")
    ap.add_argument("--edge", type=float, default=None, help="target tet edge mm (default diag/50)")
    ap.add_argument("--order", type=int, default=2, choices=[1, 2])
    ap.add_argument("--target", type=float, default=None)
    ap.add_argument("--out")
    ap.add_argument("--save-util")
    a = ap.parse_args()

    from skfem import MeshTet, Basis, FacetBasis, ElementVector, ElementTetP1, ElementTetP2, BilinearForm, LinearForm
    from skfem.helpers import sym_grad
    import pyamg
    import trimesh

    spec = json.loads(Path(a.cases).read_text(encoding="utf-8"))
    prof = pf.load(required=False)
    mat = props(a.material) if a.material else pf.material_props(prof or None, a.filament)
    target = a.target or pf.get(prof, "preferences.lean_target_util", 0.5) or 0.5
    axis = AXES[str(spec.get("build_axis", "z")).lower()]

    if a.edge is None:
        a.edge = float(np.linalg.norm(trimesh.load(a.part, force="mesh").extents)) / 50
    t0 = time.time()
    v, c, bounds = tet_mesh(a.part, a.edge)
    m = MeshTet(v.T.copy(), c.T.copy())
    el = ElementVector(ElementTetP2() if a.order == 2 else ElementTetP1())
    ib = Basis(m, el, intorder=2)
    N = ib.N
    print(f"mesh {m.t.shape[1]} tets, {N} dofs ({time.time() - t0:.0f} s)", file=sys.stderr)
    comp = np.zeros(N, int)
    for k in range(3):
        comp[ib.nodal_dofs[k]] = k
        if a.order == 2:
            comp[ib.edge_dofs[k]] = k
    x = ib.doflocs
    lo, hi = bounds
    span = np.maximum(hi - lo, 1e-9)

    C = stiffness(mat, axis)

    @BilinearForm
    def kform(u, w, _):
        eu, ev = voigt(sym_grad(u)), voigt(sym_grad(w))
        out = 0
        for i in range(6):
            for j in range(6):
                if C[i, j] != 0:
                    out = out + C[i, j] * eu[j] * ev[i]
        return out

    K = kform.assemble(ib).tocsr()
    bf = m.boundary_facets()
    fmid = m.p[:, m.facets[:, bf]].mean(1)
    # outward normals of boundary facets
    tri = m.p[:, m.facets[:, bf]]
    nrm = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0], axis=0)
    nrm /= np.linalg.norm(nrm, axis=0) + 1e-30
    cen = m.p.mean(1, keepdims=True)
    tet_of = m.f2t[0, bf]
    tcen = m.p[:, m.t[:, tet_of]].mean(1)
    flip = np.einsum("ij,ij->j", nrm, fmid - tcen) < 0
    nrm[:, flip] *= -1

    def box_of(sel):
        if "box" in sel:
            b = np.array(sel["box"], float)
        else:
            f = np.array(sel["frac"], float)
            b = lo + f * span
        return b

    def select(sel):
        b = box_of(sel)
        tol = 1e-6 * span.max()
        ok = np.all((fmid >= b[0][:, None] - tol) & (fmid <= b[1][:, None] + tol), axis=0)
        if "normal" in sel:
            n = np.array(sel["normal"], float)
            n /= np.linalg.norm(n)
            ok &= np.einsum("ij,i->j", nrm, n) >= np.cos(np.radians(sel.get("angle", 30)))
        if not ok.any():
            raise SystemExit(f"Selector {sel} picked no boundary facets")
        return bf[ok]

    def dofs_in(sel, dofs="xyz"):
        b = box_of(sel)
        tol = 1e-6 * span.max()
        fac = select(sel)
        nodes = np.unique(m.facets[:, fac])
        near = np.zeros(N, bool)
        # dofs located on selected facets: nodal dofs of their nodes + edge dofs inside the box
        for k in range(3):
            near[ib.nodal_dofs[k][nodes]] = True
        if a.order == 2:
            inbox = np.all((x >= b[0][:, None] - tol) & (x <= b[1][:, None] + tol), axis=0)
            edge_mask = np.zeros(N, bool)
            for k in range(3):
                edge_mask[ib.edge_dofs[k]] = True
            near |= edge_mask & inbox
        want = np.isin(comp, [AXES[d] for d in dofs])
        return np.nonzero(near & want)[0]

    def traction(fac, F):
        fb = FacetBasis(m, el, facets=fac, intorder=4)
        A = float(fb.dx.sum())  # no abs: some quadratures have negative weights
        t = np.asarray(F, float) / A

        @LinearForm
        def lf(w, _):
            return t[0] * w[0] + t[1] * w[1] + t[2] * w[2]
        return lf.assemble(fb), A

    def spring(fac, k, dofs):
        fb = FacetBasis(m, el, facets=fac, intorder=4)
        comps = [AXES[d] for d in dofs]

        @BilinearForm
        def r(u, w, _):
            return sum(k * u[i] * w[i] for i in comps)
        return r.assemble(fb)

    def rbm():
        B = np.zeros((N, 6))
        for k in range(3):
            B[comp == k, k] = 1
        B[comp == 0, 3] = -x[1, comp == 0]
        B[comp == 1, 3] = x[0, comp == 1]
        B[comp == 1, 4] = -x[2, comp == 1]
        B[comp == 2, 4] = x[1, comp == 2]
        B[comp == 2, 5] = -x[0, comp == 2]
        B[comp == 0, 5] = x[2, comp == 0]
        return B

    qb = Basis(m, el, intorder=2)
    vol_el = np.abs(qb.dx).sum(1)
    results = []
    for case in spec["cases"]:
        t1 = time.time()
        f = np.zeros(N)
        for ld in case.get("loads", []):
            fi, _ = traction(select(ld["select"]), ld["force"])
            f += fi
        Kc = K
        for s in case.get("springs", []):
            Kc = Kc + spring(select(s["select"]), s["k"], s.get("dofs", "xyz"))
        D = np.unique(np.concatenate([dofs_in(fx["select"], fx.get("dofs", "xyz")) for fx in case.get("fixed", [])] or [np.array([], int)]))
        free = np.ones(N, bool)
        free[D] = False
        Kc = Kc.tocsr()
        if len(D) == 0:
            Kc = Kc + sp.diags(np.full(N, 1e-10 * Kc.diagonal().mean()))
        Kf = Kc[free][:, free].tocsr()
        ml = pyamg.smoothed_aggregation_solver(Kf, B=rbm()[free], max_coarse=500, strength=("symmetric", {"theta": 0.02}))
        res = []
        uf = ml.solve(f[free], tol=1e-6, accel="cg", maxiter=800, residuals=res)
        U = np.zeros(N)
        U[free] = uf
        work = float(f @ U)
        if len(D) == 0:  # grounded case: strip rigid-body drift so displacements mean deformation
            B = rbm()
            U = U - B @ np.linalg.lstsq(B, U, rcond=None)[0]
        fac = 1.0
        if "drop" in case:
            Fref = np.linalg.norm(np.sum([ld["force"] for ld in case["loads"]], axis=0))
            k = Fref ** 2 / work
            E = case["drop"]["mass_kg"] * 9.81 * case["drop"]["height_m"] * 1000.0
            fac = np.sqrt(2 * E * k) / Fref
        g = qb.interpolate(U).grad
        e = 0.5 * (g + g.transpose(1, 0, 2, 3))
        sig = np.einsum("ij,jkq->ikq", C, np.array(voigt(e))) * fac
        u3 = utilisation(sig, axis, mat)
        ue = u3.max(0).max(1)
        mode_el = u3.max(2).argmax(0)
        p999 = wpct(ue, vol_el, 0.999)
        hot = ue >= p999
        i = int(np.argmax(ue))
        r = dict(case=case["name"], desc=case.get("desc", ""), load_factor=round(float(fac), 3),
                 p999=round(p999, 3), p99=round(wpct(ue, vol_el, 0.99), 3), peak=round(float(ue.max()), 3),
                 mode=MODES[int(np.bincount(mode_el[hot], minlength=3).argmax())],
                 where_mm=[round(float(cc), 1) for cc in m.p[:, m.t[:, i]].mean(1)],
                 max_disp_mm=round(float(np.abs(U).max() * fac), 3),
                 solver_iters=len(res), seconds=round(time.time() - t1, 1))
        if case.get("cyclic"):
            r["fatigue_util"] = round(p999 * case["cyclic"] / mat["fatigue_ratio"], 3)
        r["verdict"] = "OK" if max(p999, r.get("fatigue_util", 0)) <= target else ("MARGINAL" if p999 < 1 else "FAIL")
        results.append(r)
        print(json.dumps(r), file=sys.stderr)
        if a.save_util:
            np.savez_compressed(f"{Path(a.save_util).with_suffix('')}_{case['name']}.npz", util=ue.astype(np.float32),
                                p=m.p, t=m.t)
    worst = max(results, key=lambda r: max(r["p999"], r.get("fatigue_util", 0)))
    summary = dict(part=a.part, material=mat["material"], build_axis="xyz"[axis], target=target,
                   worst_case=worst["case"], worst_util=max(worst["p999"], worst.get("fatigue_util", 0)),
                   headroom=round(target / max(worst["p999"], worst.get("fatigue_util", 0), 1e-9), 2), cases=results)
    txt = json.dumps(summary, indent=2)
    if a.out:
        Path(a.out).write_text(txt, encoding="utf-8")
    print(txt)


if __name__ == "__main__":
    main()
