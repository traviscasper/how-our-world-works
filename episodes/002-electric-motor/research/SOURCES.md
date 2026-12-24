# Sources and claims: electric motor

"Model" means the number comes from this episode's own calculation (`kit/motor-core.js`, checked by `qa/test_motor.mjs`), not from a measurement.

| Claim in the episode | Basis |
|---|---|
| Motor about the size of a watermelon | Model geometry: housing 260 mm across, about 190 mm long without the gears |
| About eight thousand turns a minute at highway speed | Arithmetic: 9 to 1 gears, 632 mm tire, 65 mph gives 7,900 rpm |
| 12 coils and 8 magnets is a real layout | [1]: an 80 kW, 125 Nm prototype for vehicles used 12 slots and 8 poles. [2]: most production electric cars use 48 slots with 8 poles, or 72 with 12 |
| Several inventors in the 1880s found the rotating field, among them Ferraris and Tesla | [3], [4]. Ferraris built a model in 1885 and published in March 1888; Tesla's patents were granted in May 1888. Haselwander and Dolivo-Dobrovolsky developed three-phase machines from 1887 to 1889 |
| Best lead is a little past a quarter cycle | Model: 111 electrical degrees at 250 A. The excess over 90 is reluctance torque, typical of buried-magnet rotors |
| Twice the current gives about twice the turning force | Model; it is nearly linear, with a small extra term from the rotor steel. Magnetic saturation is ignored |
| More than 90% of the electricity becomes motion at highway speed | Model: 94.7% for the motor alone at 21 kW. Excludes the inverter, gears and battery |
| Best gasoline engines manage about 40% | Episode 1 sources |
| Motors use about half of the world's electricity | [5]: motor systems used 53% in 2023. An older IEA figure is "more than 40%" |
| Electronics adjust the current thousands of times a second | General engineering knowledge; not separately sourced |
| Rare earths come mostly from one country | [6]: China had 69% of mining in 2025, rising toward 90% at later stages such as magnet making |
| Some cars on sale use coils on the rotor in place of magnets | [7]: BMW and Renault |
| Axial flux motors have just reached large-scale production in a performance car | [8]: Mercedes-Benz, August 2026 |
| Iron nitride magnets are experimental | [9]: the developer targets 2029 to 2032 for automotive use |

## References

1. A. Mlot et al., Archives of Electrical Engineering, 2020. https://doaj.org/article/b2cbb4926539441292b536a1a38e085d
2. Aston University repository paper on slot and pole combinations. https://publications.aston.ac.uk/id/document/79505
3. KIT, The invention of the electric motor 1856-1893. https://www.eti.kit.edu/english/1390.php
4. IEEE Spectrum, May 1888: Tesla files his patents. https://spectrum.ieee.org/at-work/innovation/may-1888-tesla-files-his-patents-for-electric-motor
5. IEA 4E EMSA, Policy Brief 9, December 2025. https://www.iea-4e.org/emsa/publications/policy-brief-electric-motor-systems-why-are-they-important/
6. Battery Tech Online, rare earth risks. https://www.batterytechonline.com/automotive-mobility/automakers-weigh-rare-earth-risks-as-magnet-free-ev-motors-gain-ground
7. electrive, December 2026. https://electrive.com/2026/12/12/ornl-and-borgwarner-develop-brushless-magnet-free-electric-motor
8. Auto Trader NZ, August 2026. https://autotrader.co.nz/news/axial-flux-motors-now-in-motion
9. Design News. https://www.designnews.com/automotive-engineering/automakers-weigh-rare-earth-risks-as-magnet-free-ev-motors-gain-ground

These were read as search extracts, not full documents. Read references 1, 2 and 5 in full before a public release.

## Simplifications on screen

- White field lines are a drawing with the right loop count and lean, not a magnetic simulation.
- Tooth and magnet colors mark poles. Real magnets are plain metal.
- One wire layer pattern stands in for many finer strands.
- The gear housing hides a differential in a real car; here one final gear drives both wheels.
- Temperature, saturation and torque ripple in the healthy motor are ignored.
