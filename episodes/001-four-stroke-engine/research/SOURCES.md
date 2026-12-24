# Sources and claims: four-stroke engine

"Model" means the number comes from this episode's own calculation (`kit/engine-core.js`, checked by `qa/test_engine.mjs`), not from a measurement.

| Claim in the episode | Basis |
|---|---|
| About 80 fires a second at highway speed | Arithmetic: 2,400 rpm ÷ 60 × 4 cylinders ÷ 2 turns. Assumes 2,400 rpm; real cars cruise at roughly 1,500 to 3,000 rpm, or 50 to 100 a second |
| A gallon of gasoline could lift a small car about six miles | Arithmetic: 120,214 Btu per gallon [1] is 127 MJ. Lifting 1,200 kg takes 11.8 kJ per metre, so 10.8 km, or 6.7 miles. About 6 miles on the lower heating value |
| Otto's compressed-charge four-stroke engine ran in 1876 | [2], [3] |
| Mixture squeezed to about a tenth of its volume | Model geometry: 10.48 to 1. Toyota quotes 13 to 1 for one current engine [4], so many are higher |
| Pressure peaks at about 70 times normal air pressure | Model: 71.8 bar at full throttle, 2,400 rpm |
| Roughly four tons of force on the piston | Model: 71.8 bar less 1 bar outside, on an 86 mm piston, is 41 kN: 4.2 metric tons, 4.6 US tons |
| Flame needs about three thousandths of a second | Model: 44 degrees of crank turn at 2,400 rpm is 3.0 ms |
| Pressure peaks just after the top | Model: 13 degrees after. MIT course notes give 14 to 17 degrees at best timing [5] |
| Valves: intake opens 10° before top, closes 50° after bottom; exhaust opens 50° before bottom, closes 10° after top | Inside the typical ranges in the NPTEL course table [6] |
| Best spark about 24° before top | Model. NPTEL gives 15 to 45 degrees [6] |
| Best ordinary gasoline engines reach about 40% efficiency | Toyota: 40%, and 41% in hybrids [4]. EPA bench test: near 40% [7] |
| Most of the energy leaves as heat | US DOE: engine losses are 64 to 69% of fuel energy in highway driving [8] |
| Electric cars lose far less as heat | US DOE: 15 to 20% loss in the drive system, against 64 to 75% for a gasoline engine [9] |
| Hydrogen combustion cars are prototypes | [10] reported no production model offered to the public |
| Diesels light fuel by compression; four-strokes run motorcycles, mowers, generators, light aircraft | General engineering knowledge; not separately sourced |

## References

1. US EIA, Units and calculators. https://www.eia.gov/energyexplained/units-and-calculators/
2. L. Bryant, "The Silent Otto". https://muse.jhu.edu/article/895172/summary
3. Nicolaus Otto, Wikipedia. https://en.wikipedia.org/wiki/Nicolaus_Otto
4. Toyota, engine pages. https://global.toyota/en/powertrain/engine/ and https://wikiwand.com/en/Toyota_Dynamic_Force_engine (compression ratios)
5. MIT 2.61, lecture 3. https://www.ocw.mit.edu/courses/2-61-internal-combustion-engines-spring-2017/e9421a34d0cd5c5fc4fc81365975503e_MIT2_61S17_lec3.pdf
6. NPTEL, engine emissions module 1. https://archive.nptel.ac.in/content/storage2/courses/112104033/lecture1/1_4.htm
7. EPA, SAE 2019-01-0249. https://www.epa.gov/sites/default/files/2020-08/documents/sae-2019-01-0249.pdf
8. FuelEconomy.gov, Where the energy goes. https://www.fueleconomy.gov/feg/atv.shtml
9. FuelEconomy.gov, electric cars. https://fueleconomy.gov/feg/atv-ev.shtml
10. CarExpert, Toyota hydrogen engines. https://carexpert.com.au/car-news/toyota-pushes-on-with-hydrogen-power-to-keep-engines-alive

These were read as search extracts, not full documents. Read references 2, 5 and 7 in full before a public release.

## Simplifications on screen

- The gas dots are symbols and their number is not to scale. By weight there is about 14.7 times as much air as fuel.
- Fuel is shown arriving with the air, as in port injection. Many current engines inject straight into the cylinder.
- The combustion model has no knock, so real engines may need later spark at low speed and full throttle.
- The belt drive has no tensioner, and bearing caps, oil passages and gaskets are left out.
- The engine and car are original generic designs. No manufacturer's drawings were used.
