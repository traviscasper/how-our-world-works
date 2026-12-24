# Sources and claims: How an autonomous vehicle navigates

| Claim in the Short | Basis |
|---|---|
| Laser pulses are timed to build a point cloud | [1] |
| Radar gives speed and works in bad weather | [1], [2] |
| Cameras read color, signs and signals | [1] |
| Software finds objects, predicts, then plans a path | [1], [3]: sensing, perception, localization, planning, control |

## References

1. Physics Today, Self-driving cars find their way in the world. https://physicstoday.aip.org/quick-study/self-driving-cars-find-their-way-in-the-world
2. NVIDIA, How Does a Self-Driving Car See? https://blogs.nvidia.com/blog/2019/04/15/how-does-a-self-driving-car-see
3. Mobileye, The Self-Driving Stack. https://www.mobileye.com/blog/autonomous-vehicle-day-the-self-driving-stack

These were read as search extracts, not full documents. No engineer or subject expert has reviewed this episode.

## Simplifications on screen

- The dots are real: 24 beams by 230 bearings were ray cast against the street model. Real sensors return far more.
- Not every system uses lidar. Some rely mainly on cameras.
- Maps, positioning and human backup are left out.
- The technology is in use in limited areas and still developing. The Short does not claim it is solved.
