"""Deterministic printability checks on a triangle mesh (mm units).

Import in build scripts:  from printlab.meshcheck import require_one_body
"""
import math
import numpy as np
import trimesh


class PartError(Exception):
    pass


def load_parts(path):
    """Return {name: Trimesh} for STL/OBJ/3MF/PLY. A 3MF or scene gives one entry per object."""
    obj = trimesh.load(str(path), force=None)
    if isinstance(obj, trimesh.Scene):
        parts = {}
        for name, geom in obj.geometry.items():
            # apply scene transforms so parts sit where the file puts them
            nodes = obj.graph.geometry_nodes.get(name, [])
            for i, node in enumerate(nodes or [None]):
                g = geom.copy()
                if node is not None:
                    T, _ = obj.graph[node]
                    g.apply_transform(T)
                parts[name if len(nodes) <= 1 else f"{name}#{i}"] = g
        return parts
    return {str(path).replace("\\", "/").split("/")[-1]: obj}


def bodies(m):
    """Number of disconnected solid bodies (shells nested inside others count with their parent)."""
    comps = m.split(only_watertight=False)
    if len(comps) <= 1:
        return 1
    # a shell fully inside another (an internal void) is not a separate body
    outer = 0
    vols = sorted(comps, key=lambda c: -abs(c.volume))
    kept = []
    for c in vols:
        inside = any(k.is_watertight and k.contains([c.centroid])[0] and abs(c.volume) < abs(k.volume) for k in kept)
        if not inside:
            outer += 1
        kept.append(c)
    return outer


def require_one_body(m, name="part"):
    """Raise if a part is not a single watertight body. Catches floating stubs and unioned-but-separate pieces."""
    n = bodies(m)
    if n != 1:
        raise PartError(f"{name}: {n} separate bodies (expected 1). Something is floating or not fused.")
    if not m.is_watertight:
        raise PartError(f"{name}: not watertight; repair before export.")
    return m


def first_layer(m, tol=0.05):
    """Contact area (mm2) and narrowest width (mm) of faces touching the bed (min z)."""
    z0 = m.bounds[0, 2]
    fz = m.triangles[:, :, 2]
    mask = (m.face_normals[:, 2] < -0.99) & (np.abs(fz - z0).max(axis=1) < tol)
    area = float(m.area_faces[mask].sum())
    if not mask.any():
        return 0.0, 0.0
    pts = m.triangles[mask][:, :, :2].reshape(-1, 2)
    try:
        _, ext = trimesh.bounds.oriented_bounds_2D(pts)
        width = float(min(ext))
    except Exception:
        width = float(min(np.ptp(pts, axis=0)))
    return area, width


def overhang_area(m, max_deg=45.0, tol=0.05):
    """Area of down-facing surface steeper than max_deg from vertical, excluding the bed face."""
    z0 = m.bounds[0, 2]
    nz = m.face_normals[:, 2]
    lim = -math.cos(math.radians(max_deg))  # normal z below this = overhang beyond max_deg
    on_bed = np.abs(m.triangles[:, :, 2] - z0).max(axis=1) < tol
    mask = (nz < lim) & ~on_bed
    return float(m.area_faces[mask].sum())


def thin_fraction(m, min_wall, samples=1500, seed=0):
    """Fraction of surface area whose local thickness (inward ray) is under min_wall."""
    if not m.is_watertight:
        return None
    pts, fidx = trimesh.sample.sample_surface(m, samples, seed=seed)
    n = m.face_normals[fidx]
    origins = pts - n * 1e-3
    locs, ray_idx, _ = m.ray.intersects_location(origins, -n, multiple_hits=False)
    if len(ray_idx) == 0:
        return 0.0
    d = np.linalg.norm(locs - origins[ray_idx], axis=1)
    return float((d < min_wall).sum() / samples)


def mass_estimate(m, density, line_w=0.45, walls=3, layer=0.2, top_bottom=5, infill=0.15):
    """Rough slicer-style mass (g): solid shell of wall thickness over the surface plus sparse infill inside.
    Shows why many small holes save little: each hole adds shell area."""
    vol = abs(m.volume) / 1000.0  # cm3
    t_side = walls * line_w
    t_tb = top_bottom * layer
    t = (t_side + t_tb) / 2.0
    shell = min(vol, m.area * t / 1000.0)
    core = max(vol - shell, 0.0)
    return density * (shell + core * infill), dict(volume_cm3=vol, shell_cm3=shell, core_cm3=core)


def brim_advice(height, contact_mm2, base_width, ratio=3.0, min_contact=300.0):
    tall = base_width > 0 and height > ratio * base_width
    small = contact_mm2 < min_contact
    if tall or small:
        why = []
        if tall:
            why.append(f"height {height:.0f} > {ratio:g}x base width {base_width:.1f}")
        if small:
            why.append(f"bed contact {contact_mm2:.0f} mm2 < {min_contact:.0f}")
        return "Outer brim only, 5 to 8 mm, set by hand (auto brim may add none): " + "; ".join(why)
    return "No brim needed by geometry"
