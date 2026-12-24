# Surveyor's report, 111/0 Beaucidine Glacier, round r0

No feedback and no open findings for this role. The findings in the list are all from an earlier run.

## Trims

| trim | shows | cover |
|---|---|---|
| `glacier` | all walked ground: terraces, canyons, tower rooms, exit tunnels, the corridor to Fei'Yin | 99.3% |
| `tower-stairs` | the six stairways down to Pso'Xja, which run under a hood in the tower and then under the open ground | 99.6% |

Both together show 99.7% of the floor. Each trim has one operation, a cut 3 yalms over its floor.

- `glacier` loses the trees, the tower roofs, the gate of Fei'Yin, the rock over the two exit tunnels and the high ground nobody reaches.
- `tower-stairs` needs a trim of its own because the ground lies over the lower part of the stairs. Its targets are two boxes for each tower, the stairs outside and the round room, with heights that leave out the hood and the ground above.
- Wall lines keep the default settings. I tried `waist_yalm` 0.6 and 2, `cliff_drop_yalm` 2 and `shortest_line_yalm` 12 on `glacier`, and went by the printed counts. None gained enough to change it: 12 dropped 21 lines but also 282 px of line.

## Unsure

- The game map draws outlines of high ground nobody reaches. The trims remove that ground, and the handoff `high-ground-removed` says so. If the editors want it drawn, a trim that keeps it would help.
- The tops of the stair hoods and buttresses count as floor in the data. I left them in the count, but tell the cartographer not to draw them as floor (`tower-hoods`).
- Away from the towers `tower-stairs` leaves ragged ground and stray wall lines. The city tracer alone did not remove them. The handoff `two-trims` warns of it.
