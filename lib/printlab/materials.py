"""Typical FDM material properties for screening, by material family.

Conservative printed-part values (not datasheet injection-moulded values).
Strengths in MPa: S_L along the layers (in-plane tension), S_T across the
layers (layer peel), S_S interlayer shear. E/E_T in MPa. Density g/cm3.
snap_strain = working allowable strain for an in-plane snap arm (fraction);
halve it for arms that bend across layers. heat_c = rough softening point.

A filament in the user's profile can override any key with a "props" block
(from its TDS or the user's own tests). Those values win.
"""

MATERIALS = {
    "PLA":  dict(density=1.24, E=3200, E_T=2800, nu=0.33, G_T=1100, S_L=40, S_T=20, S_S=15,
                 elong=0.08, snap_strain=0.012, heat_c=55, fatigue_ratio=0.3),
    "PETG": dict(density=1.27, E=2000, E_T=1800, nu=0.38, G_T=700, S_L=40, S_T=25, S_S=18,
                 elong=0.24, snap_strain=0.024, heat_c=70, fatigue_ratio=0.35),
    "ABS":  dict(density=1.04, E=2000, E_T=1700, nu=0.35, G_T=650, S_L=33, S_T=18, S_S=13,
                 elong=0.10, snap_strain=0.015, heat_c=90, fatigue_ratio=0.3),
    "ASA":  dict(density=1.07, E=2000, E_T=1700, nu=0.35, G_T=650, S_L=35, S_T=19, S_S=14,
                 elong=0.10, snap_strain=0.015, heat_c=90, fatigue_ratio=0.3),
    "PA":   dict(density=1.14, E=1500, E_T=1200, nu=0.40, G_T=450, S_L=50, S_T=30, S_S=20,
                 elong=0.50, snap_strain=0.04, heat_c=80, fatigue_ratio=0.4),
    "TPU":  dict(density=1.21, E=30, E_T=25, nu=0.48, G_T=9, S_L=25, S_T=12, S_S=8,
                 elong=4.0, snap_strain=0.5, heat_c=60, fatigue_ratio=0.5),
}

NOTES = {
    "TPU": "Linear stress screening is not meaningful for TPU; judge by test prints.",
    "PA": "Nylon loses roughly a third of its stiffness when it absorbs moisture; dry before use.",
}


def props(material="PLA", override=None):
    m = material.upper()
    if m not in MATERIALS:
        raise SystemExit(f"Unknown material {material}; known: {', '.join(MATERIALS)}")
    p = dict(MATERIALS[m])
    if override:
        p.update(override)
    p["material"] = m
    return p
