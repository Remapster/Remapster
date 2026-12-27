# Zeruhn Mines, 172/0, round r0

One trim, `mine`, shows the whole map: no large floor lies over another.

- `cut` 2.5 yalm over the floor: takes off the rock ceilings and arches.
- `notfloor` on the roofs of the four plank sheds in the great chamber: the data counted one as floor.
- `waist_yalm` 0.6 instead of 1: the great chamber's wall is then nearly whole. With the default it was broken in many places. The cost is a small piece of the canal's east wall at its north end.

The cover passes: 99.85% of the walkable floor shows, and no hidden patch reaches 20 square map units. What stays hidden is almost all bank under the two ends of the canal bridge (handoff `bridge-over-banks`).

The trim removes no shape the game map draws. There was no feedback and there are no findings.

## Unsure

- The southwest pool: the game map fills it as water, the brief does not list it (`southwest-pool`).
- `mg extract water` says that no water shows from above, while the brief lists the canal as water. The picture and the game map show the canal.
- The rock pillar in the great chamber is real, but the game map leaves it out (`rock-pillar`).
- The west way of the small loop, at (263, 334): the game map draws it open, but rocks lie across it and the data has no walkable floor for about one map unit (`small-loop-rocks`). The trim leaves the rocks.
