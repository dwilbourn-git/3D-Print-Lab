# Daily-use load library

Design loads already include a margin for misuse. Pick the cases that fit; scale by the user's description. "Cyclic" is the fraction of the load repeated day to day (for the fatigue estimate).

| Case | Design load | Applied as | Held by | Cyclic | Typical parts |
|---|---|---|---|---|---|
| Pocket squeeze | 100 N | Spread over the large face | Opposite face on a soft spring (k about 0.01 N/mm per mm2) | 0.5 | Wallets, cases, cards |
| Sat on, flat | 400 N | Spread over the top face | Opposite face, soft spring | 0.6 | Anything kept in a back pocket |
| Sat on, bridging | 300 N | Centre strip | Two end strips (3-point bend) | 0.5 | Long flat items in a pocket |
| Twist in hand | 40 N couple | Opposite corners, opposite directions | Self-equilibrated | 0.4 | Flat cases, lids |
| Pinch | 50 N | Two small opposing patches | Self-equilibrated | 0.3 | Clips, open ends |
| Drop | 1 m, part plus contents mass | Corner or edge patch, energy method | Far face fixed | none | Handheld items |
| Hand press | 50 N (thumb), 150 N (palm) | 10 mm or 40 mm patch | Mounting faces | 0.5 | Buttons, lids, stands |
| Hang weight | weight x 3 | At the hook or shelf edge | Screw holes or clamp faces | 1.0 | Hooks, brackets, shelves |
| Crank or knob torque | 2 Nm by hand, 5 Nm by drill clutch | Couple on the handle | Shaft key or flats | 0.5 | Cranks, knobs, adapters |
| Spool or reel weight | 1.2 kg spool x 2 | On the axle between supports | Slots or bearings | 1.0 | Spool holders, rewinders |
| Snap or clip flex | the deflection, not a force | Use joins/print-lab snap | | per use | Snaps, clips |

## Turning a story into a case
1. What touches it, with what, how hard? (person sitting about 400 N on a small item, hand about 50 N, drop from pocket height about 1 m).
2. Where does it react? Fixed faces, springy supports (pocket, cushion) or nothing (self-balanced squeeze or twist).
3. How often? Once (static only), daily (add fatigue), constantly (creep: keep PLA under 25% of strength for sustained loads, and away from heat).

## Heat
PLA softens about 55 to 60 C (car dashboards, dishwashers, sunny windows). For those, switch material before running numbers.
