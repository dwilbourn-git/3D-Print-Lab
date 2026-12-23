# Geometry, orientation and splitting

Starting values for FDM with a 0.4 mm nozzle. Tags: [Sn] sources in `shared/sources.md`; [A] author's prints. The user's print log overrides all of these.

## Geometry
| Rule | Value | Source |
|---|---|---|
| Minimum wall | 1.2 mm; never below one line width (0.45) | [S1] [S17] |
| Wall widths on 0.4 nozzle | 1 = 0.45, 2 = 0.9, 3 = 1.35, 4 = 1.8 mm | [S17] |
| Minimum feature | 2 mm | [A] |
| Overhang | 45 deg without support; good cooling to 60 deg | [S1] [S17] |
| Bridge | up to 10 mm | [S1] |
| Bed-side edges | 45 deg chamfer, not fillet; fillet vertical edges | [S1] [S17] |
| Horizontal holes | teardrop (90 deg point up) or flat roof, or drill after | [S1] [S8] |
| Counterbore on bottom face | one-layer sacrificial bridge, drill out | [S1] |
| Text | raised or sunk about 1 mm | [S1] |
| Curves | check real polygon count; smooth shading hides facets | [S17] |
| Enclosures | 2 mm walls, 0.5 to 1 mm air round contents, ports +1 mm per side | [S1] [S6] |
| Stiffening | ribs and gussets, not thicker plates | [S1] |
| Walls vs infill | walls add more strength per gram than infill (bending stress peaks at the surface) | [S24] |

## Orientation and strength
| Rule | Source |
|---|---|
| Layers peel far more easily than they stretch: interlayer strength is roughly half of in-plane. | [S1] [S27] |
| Cantilevers built along Z lose about 50% elongation and 20 to 30% strength. | [S6] |
| Snap fits, gear and ratchet teeth: print on their side. | [S5] |
| Flat side down; threads, holes and engraved text face up. | [S1] |
| A large first-layer contact prints reliably; tiny contacts and parts starting mid-air turn to spaghetti a few layers in. | [A] |
| A flat-printed shell can be as strong as upright overall, and its spring features bend along layers (author's wallet FEA: spring strain 146% of allowance upright vs 53% flat). | [A] |


### Lessons from generated models
| Rule | Source |
|---|---|
| Stacked features must each sit on something at least as wide. A gear placed above a narrower hub leaves its teeth overhanging; extend the wider feature down to the bed or put it first. | [A] (caught in model review) |
| A blind bore printed on its side or with its closed end up needs a 45 deg roof or cone end, not a flat ceiling. | [A] |
| After cutting a bore or pocket, check the part is still one body: a bore longer than its hub leaves the far end floating, and the slicer prints it without complaint. | [A] |
| A shaft printed lying on a flat that doubles as its drive key needs no supports, but the narrow flat is an adhesion risk: see plate layout in `slicer-process`. | [A] |
| A gear train multiplies jam torque. Where a reduction drives a mechanism that can jam, add a slip clutch or a deliberately weak, cheap, easy-to-reprint link. | [A] (**printed**: a clutch slipping between sprung arms and grooves worked; its slip torque is unmeasured) |
| A shaft that carries twist must not be printed standing up. A 9 mm PETG hex shaft printed in one with its gear snapped across the layers during assembly. Make it a separate pin, printed lying down, held by a collar trapped behind the gear. | [A] (**printed**: the lying pin survived a full rewind) |
| Give any small part that must be pushed into an enclosed pocket a through hole behind it, so that a rod can push it home or out. | [A] (**untested**) |
| Before printing or animating an assembly, move every part along its real assembly path in the model and test for collisions in small steps. A clash check of the finished assembly misses parts that cannot get there. | [A] (caught wrong assembly orders twice) |
| Check moving parts with realistic sag and tilt, not only in their ideal positions: a guide that cleared through its whole cycle in the model jammed in use. | [A] (**printed**) |

## Splitting
| Rule | Source |
|---|---|
| Split to remove supports and get the best orientation for each piece. | [S17] |
| Avoid straight cuts through high-stress zones; use keyed or zig-zag cuts, internal lugs. | [S9] |
| Add pegs or dowels for alignment; fewer parts and standard connectors. | [S17] [S9] [S13] |
| Put seams on edges or colour boundaries where they will not show. | [A] |

## Scaling
- Small features that fail at 100% may print at 200%. Apply joint clearances after scaling, never scale them. [A]
- Snap pins with heads under 5 mm get fragile. [S1]

## Saving material
- Big openings beat many small holes. At 15% infill a part is mostly skin, and every hole adds its own perimeter walls. [A]
- Remove whole members that carry little load (base plates under frames, solid webs), then thin what is left.
- Taper cantilevers; put material at the surface (I-beam, tube) rather than the middle.
