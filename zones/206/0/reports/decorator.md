# Qu'Bia Arena, map 206/0, round r1

## Findings

- **F002, fixed**: the arrow to Fei'Yin points west again, from the end of the short way past the exit, with the name left of its tip. In r0 I turned it east because a handoff said so, and did not check that against the place where people arrive. `gate-step` is gone with the hall.

## New, for the new floorplan

- **Platform in the chamber**: its edge and its two steps are faint stair lines, from the height map.
- **Pattern on the platform**: a ring and four groups of three hexagons, from the texture map. It is the chamber's one feature.
- No water and no other names: the data has none, and there is no game map.

## Unsure

- No finding asked for the pattern. If it is too much for a floor people walk on, take out `platform-hexagons` first, then `platform-ring`.
- The platform's edge runs about 3 px from the two western pillars and 4 px from the eastern one. That is its true place.
