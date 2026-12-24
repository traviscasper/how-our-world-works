# QA report: electric motor

December 23, 2026. Rerun with the two test scripts in this folder.

## Mechanics and physics

```
PASS  Gear pairs sit at exactly their meshing distance  [120.00 and 128.00 mm]
PASS  Reduction is 9 to 1  [9]
PASS  Peak torque suits the size (180-300 Nm)  [247.5 Nm]
PASS  Peak power is 80-150 kW  [145.4 kW (195 hp) at 8500 rpm]
PASS  Full torque from standstill to the base speed  [5000 rpm]
PASS  Still makes useful power at 12,000 rpm  [139.5 kW]
PASS  Best efficiency is 94-97.5 %  [97.4 % at 6500 rpm, 50 % pedal]
PASS  Cruising efficiency is above 88 %  [94.7 %, 20.6 kW at 99 km/h]
PASS  Three coil currents always add to zero  [1.7e-13 A]
PASS  Three phases give perfectly steady torque  [ripple 5.7e-14]
PASS  Field aligned with the rotor gives no torque  [0 Nm at 0 deg]
PASS  Best lead angle is a little past 90 deg  [111 deg, 111.5 Nm]
PASS  Braking sends power back to the battery  [50.0 kW back, 97.3 % of what the wheels gave]
PASS  Losing one coil set halves torque and makes it pulse to zero  [74.2 of 148.5 Nm]
PASS  Overheated magnets cut peak torque  [197.1 of 247.5 Nm]
```

## Interactive page

```
PASS  Page loads and the rotor turns  [128]
PASS  Braking returns power  [-40.6]
PASS  Lost coil set halves torque  [37 of 74 Nm]
PASS  Frozen electronics lock the rotor onto a pole  [630.4]
PASS  Cycle strip steps the field  [180]
PASS  Tapping a part names it  [Rotor]
PASS  Challenge 1: wrong then right  [111]
PASS  Challenge 2: using power, right, too much  [Good catch: 50 kW going back. In one min]
PASS  Challenge 3 accepts the real fault  [magnets]
PASS  Episode audio plays  [5.7]
PASS  Episode hands over to Explore at the end  []
PASS  No sideways scroll at 390 px  []
PASS  No script errors  []
```

## Models

Every boolean cut passed the watertight check. Motor GLB: 2764 KB.

## Video

| File | Size | Length | Loudness |
|---|---|---|---|
| Film | 1920x1080, 30 fps, 1,800 frames | 60.0 s | -15.2 LUFS, -1.5 dBTP |
| Short | 1080x1920, 30 fps, 773 frames | 25.8 s | -15.3 LUFS, -1.5 dBTP |

Still frames from both were inspected across their length. Neither was watched in motion or listened to.
