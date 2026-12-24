# QA report: four-stroke engine

December 23, 2026. Generated from the test runs; rerun with the two scripts in this folder.

## Mechanics and physics

```
PASS  Stroke equals twice the crank throw  [86.0 mm]
PASS  Displacement is a 2.0 L four  [1.998 L]
PASS  Compression ratio is in the normal petrol range 9-13  [10.48:1]
PASS  Valves never touch the piston when timed correctly  [2.51 mm minimum, in at 4.75]
PASS  Interference engine: a stuck-open valve would be hit  [-5.07 mm]
PASS  Both valves shut from 230 to 490 deg  [sealed for compression and most of the power stroke]
PASS  Firing order is 1-3-4-2, evenly spaced  [1-3-4-2]
PASS  Exactly one cylinder is on its power stroke at any moment  [720 angles]
PASS  Peak pressure at full throttle is 50-90 bar  [71.8 bar at 13 deg after TDC]
PASS  Peak gas temperature is 2200-2900 K  [2766 K]
PASS  Full-throttle torque is 160-215 Nm for a 2.0 L  [182.3 Nm, 45.8 kW]
PASS  Power at 6000 rpm is 85-130 kW  [94.9 kW]
PASS  Best spark timing is 15-35 deg before TDC  [24 deg, 182.3 Nm]
PASS  A dead cylinder costs 20-40 % of torque  [29.3 % lost]
PASS  Without spark the gas still compresses to 12-25 bar  [24.1 bar]
PASS  A leaking valve lowers peak pressure  [47.1 bar, torque 148.5]
PASS  Engine roughly balances friction near idle at small throttle  [35.5 Nm]
PASS  2400 rpm four-cylinder fires 80 times a second  [2400/60 x 4/2]
```

## Interactive page

```
PASS  Page loads and the engine turns  [249]
PASS  No-spark fault cuts torque  [The mixture is squeezed and then simply expands again. Nothing burns, so cylinder 1 is dead weight for the other three. Torque falls by 29%.]
PASS  Snapped belt ends in piston-valve contact  [The piston in cylinder 1 has just hit an open exhaust valve, only 97° after the belt broke]
PASS  Cycle strip sets the crank angle  [432]
PASS  Tapping a part names it  [Cylinder block]
PASS  Challenge 1 accepts the right answer  [Right. The spark fires about 24° before the top of]
PASS  Challenge 2: wrong then right  [85.5% of the best. The push still arrive / Tuned: 100.0% of the best possible. Pres]
PASS  Challenge 3 accepts the real fault  [spark]
PASS  Episode audio plays  [9.9]
PASS  Episode hands over to Explore at the end  []
PASS  No sideways scroll at 390 px  []
PASS  No script errors  []
```

## Models

Every boolean cut in the engine passed the watertight check at build time. Engine GLB: 3991 KB. Car GLB: 1158 KB.

## Video

| File | Size | Length | Loudness |
|---|---|---|---|
| Film | 1920x1080, 30 fps, 1,800 frames | 60.0 s | -15.5 LUFS, -1.4 dBTP |
| Short | 1080x1920, 30 fps, 949 frames | 31.6 s | -15.2 LUFS, -2.4 dBTP |

Still frames from both were inspected across their length, including the busiest moments. Neither was watched in motion or listened to.
