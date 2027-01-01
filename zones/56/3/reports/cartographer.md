# Map 56/3 Periqia, regeneration run, round r1

## Feedback

- **ticket-2026-12-31** (done): data-unreached is off ledge-t8a7b4, the line of the deck without stairs at (1103,1253), so it is as strong as the lines of the decks beside it. This takes back what F003 of the last run asked for. The handoff entry store-decks says so too. The ticket changed nothing else.

## Findings

- **F008** (fixed): Four natural ledges, one along each step, each starting on the outer wall: ledge-41 (785,1043) to (813,1050), ledge-42 (1007,1008) to (979,997), ledge-43 (1041,979) to (1060,985), ledge-44 (1235,913) to (1242,941). The floor is unchanged. Three end in the open, where the heights turn to an even slope. One differs from the finding: ledge-43 ends on the standing rock wall-t7109d, not in the open at (1058,982). At x 1056 the ground is still 4.5 yalm below and 6.7 above, right beside the rock, so an open end would show a gap of 2 px where nobody gets up. The way up there goes round the east side of the rock, between it and the basin; it is open in the preview, and svgq reach finds nothing cut off.
- **F009** (fixed): floor-15 and floor-14 have data-covered="yes". In the preview both ways past have dashed sides that fade out. No shape changed.

## Findings of the last run

- **F004** (fixed): data-pit is off all eight outlines. Their lines and the openings in the floor stay, and the handoff tells the decorator that they hold water.
- **F001** (fixed): Both hall floors are now one step darker than the terraces. Set: lowest -11.67, main floor 18.33, highest 108.33. The main floor's number did change: with --lowest alone (-14.67, main floor 15.33) the step's edge lay at about 7.8 yalm and left ragged patches along the outer walls. Now it lies at about 10.8, on the terrace cliffs, and the floor at 15.33 keeps the plain colour. The highest had to go up because the scale needs 120 yalm. In the round chambers the step's edge crosses the ramp, and a small lighter patch is left at the wall near (995,985) and (803,1062), where the ground rises.
- **F002** (fixed): The four floors go on over their flights to the foot of the steps, at x 1002, 1047, 1066 and 1130. The rails stay as they were.
- **F003** (fixed then, now overturned by ticket-2026-12-31): data-unreached was put on the deck's line.
- **F007** (fixed): Both doorways have a short built wall from each side and are 8 px wide, as measured by svgq doors. At _jk0 the tunnel's walls also moved out by 3 to 4 px to where the data has them, so that the short walls show.

## Still holds from the first drawing

- One cave floor with natural walls, open at the nine passages; the way past each is a straight piece of 36 px.
- The terraces come from the heights. The lower way under each rope bridge stays open.
- Spikes a few px wide, the jambs of the gates and the small boulders are left out, and so is the line that joined two store rooms (stray-room-line).
- The small basins are drawn beside the bridges only. The rock at (966,996) lies a little north of its place, clear of the basin's line.

## Unsure

- The main floor of the tone is set to 18.33, though F001 asked to keep it. The colour of the main floor is the same.
- The standing rocks, the columns and the cliffs in the round chambers are not on the game map. They are drawn because people walk round them.
- The way between the standing rock and the basin at (1080,979) is drawn about 7 px wide from line to line. In the lowest trim the rock is narrower at its foot, so the real way is wider. The rock's outline is left as it was.
