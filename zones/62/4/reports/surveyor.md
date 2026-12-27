# Halvung, map 62/4: survey, round r0

The map is one lava cave: a low hall in the east, and two ways that climb from it, north to Mount Zhayolm and south to Bhaflau Thickets. No floor people walk on lies over other floor, so one trim is enough.

## The trim

`cave` shows all of it. It has three operations:

- `cut`, 3 yalms over the floor: takes the cave roof and the beams of the two gates away.
- `notfloor`, twice: the tops of the two gate beams, 6 yalms up, which the data counts as floor of level 1. Nobody gets up there.

The cover passes: 99.1 % of the floor shows, and no patch is missing. What stays hidden is a thin rim under the leaning cave walls.

I tried other settings for the wall lines (`waist_yalm`, `reach_yalm`, `city_deepest_line_yalm`, `shortest_line_yalm`). None did better than the defaults, so I kept those.

## Remarks and findings

There were none.

## What I am unsure of

- **How far the ways should be drawn past the exits.** The data has floor well past both zone lines, and in the north it bends west where the game map goes straight on. I show all of it; see `cave-ends` in the handoff.
- **The class of the wall line.** It is traced as a built wall, though this is a cave. No setting I tried changed that; see `cave-walls-natural`.
