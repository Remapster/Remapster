# Sea Serpent Grotto, map 176/1, round r0

First drawing. There were no remarks and no findings.

## How it was drawn
- The cave walls follow the edge of the rock in the trim `caves`, drawn in by 1.5 px and simplified. A script, `scratch/build.py`, made them; I then compared most of the map with the pictures. Where a wall runs along a traced line it keeps that line's id, so many traced lines count as moved.
- The ledges, the walkway, the bridges and the hollows were placed by hand from the heights.
- All seven doors have their true width, with short walls on both sides.

## Differs from the game map on purpose
- Added, because people walk there: the way to Norg, the plank chamber with its tunnel, and the two tunnels to the raised walkway of the south chamber.
- The way to Norg ends a little past the zone line; the data goes on further.

## Left out on purpose
- Five burrows in the south-east chamber, which lead nowhere.
- Ledges round the shallow gravel dips, and (until r2, see F005) at the step from the planks down to the rock east of them (0.87 yalm on the floor people stand on, though the height map shows 1.1 to 1.5).
- `svgq finish` still lists over a hundred drops with no line. Many of the tallest are in the trim `under-bridges` outside the south chamber, where the surveyor says not to use it. Others lie past the Norg zone line. I did not look at each of the smaller ones.

## Unsure
- The three green hollows: I left them open for water. The surveyor saw only bare rock in them.
- The gravel dips have a rim of up to about 1.5 yalm in places, over the climb of 1 yalm.
- Straight, built walls round the plank chamber: the floor is planks, but the wall itself is rock.
- The height tone is the automatic one and hardly shows on this map. Setting it by hand made a patchy tone in the east ring, so I took that back.

# Round r1

- **F001**, fixed: the raised stage in the plank chamber has its ledge along y 652, open at the rope ramp (x 378 to 387). I had missed this drop in r0.
- The planks' east edge was measured again because r0 gave its height without saying that the height map disagrees. It kept no line in r1; r2 changed that.
- `svgq lint` now names the short piece of ledge west of the ramp as a stub and a loose end; it is meant.
- Nothing else in the drawing changed.

# Round r2

- **F005**, fixed: the planks' east edge has its ledge (`ledge-43`), as on map 176/3. It goes on along the east side of the stairs to the rock wall, where the drop is taller. The stairs stay open.
- This reverses my choice of r0 and r1. The floor people stand on drops only 0.87 yalm there, under the climb of 1 yalm, and by that measure people can step back up. Map 176/3 has the same step with a line, so the two are now drawn alike.
- Unsure: whether such a step should have a line at all. If not, it should be taken out on both maps.
- Nothing else in the drawing changed.

# Regeneration run of 2026-12-31, round r0

- **central-steps-ledges**, done: four natural ledges in H-8 (`ledge-44` to `ledge-47`), at the points of the remark. The second from the north ends in a point at (1016,1031) with the gap beside it; the other three meet both walls.
- To keep that gap I moved the east wall beside it (`wall-19`, x 1007 to 1030) and the floor's edge out by up to 4 px, to the edge of the rock. It had been drawn inside the rock edge, under 6 px from the ledge's end, and compose joined the two.
- **east-steps-ledges**, done: four natural ledges in K-7 and K-8 (`ledge-48` to `ledge-51`), at the points of the remark, each from wall to wall.
- Two end points were moved by 1 to 2 px onto the wall: the west end of `ledge-44` and the east end of `ledge-46`. compose joins the others.
- The heights and the drops in `stops.geojson` agree with both remarks.
- `stops.geojson` also has drops of 1.7 to 1.8 yalm at (868,640) and (796,830). They are the inner edge of a narrow shelf along the cave wall, so they get no line (W-05).
- `svgq lint` names the free end of `ledge-45`; it is meant.
- Nothing else in the drawing changed. I checked the two tunnels closely and the rest only on the whole preview.

## Unsure
- The gap beside `ledge-45` is only about 5 px wide on the finished map. It shows close up, but is small at full view.
- This run's folder has no `walls.svg`, so nothing could be compared with the traced lines.
- The brief names the trims `caves` and `under-bridges`, but the pictures here are L0, L1 and L2. I used L0.

## Round r1 of this run

- **F007**, fixed: the three deep hollows are pits, each one closed line with `data-pit`. The two in the south chamber keep their outline. In H-7 the pit begins at the inner rim, and the gravel shelf west and north of it is now floor.
- Why the shelf is floor: the unseen wall runs along the inner rim at the shelf's height, and the walkable data leaves the shelf out where it carries the water flag, as with the other dark gravel.
- The walkway's edges were cut in pieces, because each pit needs a closed line of its own. No edge moved.
- **F009**, fixed: the line of the low plank stage is gone (`ledge-41`, `ledge-42`). `ledge-43` stays. This takes back F001, as the rule has changed since.
- This replaces the earlier note that the hollows were left open for water.

### Unsure
- Nobody has tried in the game whether people can stand on the H-7 shelf.
- The bank down to it has no ledge, like the other gravel dips. Its height could not be measured, as the height map has no data on the shelf.
- Map 176/3 may still have a line on the same plank stage.

# Second regeneration run of 2026-12-31, round r0

- **hollows-with-water**, done: the three hollows are ponds and no pits. `data-pit` is gone from `ledge-t25a07`, `ledge-t295ee` and `ledge-t68c4f`, and no floor lies inside. The two in J-12 keep their lines unchanged.
- In H-7 the edge is now the shore (`wall-41`, thin, for wading in) and the shelf is no floor. The shore starts at (1060,893): the first two points of the remark, (1068,897) and (1062,893), lie on the wall line.
- **central-steps-ledges** and **east-steps-ledges**: drawn in the last run and unchanged.
- Beyond the remark: the brief now lists ten more hollows with water, and W-12 asks for a pond in each. Nine of them are drawn as five ponds with a thin shore: G-5 (`wall-42`), F-6 (`wall-43`), L-11 (`wall-44`), M-10 (`wall-45`, two of the table) and the south-east chamber (`wall-46`, `wall-47`, four of the table). They were plain floor before.
- The handoff no longer says that these hollows are dry or that the dark gravel is floor.
- `svgq reach` finds all exits and passages open. `svgq lint` names only the free end of `ledge-45`, which is meant.

## Unsure
- The nine further hollows come from the data and the rule. No editor's remark names them, and I know of no one who looked at them in the game.
- That people can wade in them is taken from H-7, which has the same ground. If they cannot, the way to door _4w5 needs another look, as the water lies across it.
- The tenth, at C-6 (397,775), is still floor: the data's water ends there in a straight cut. I ask the editor in the handoff.
- Small puddles in the south-east chamber stay floor, also with a question.
- In M-10 the water is drawn up to the top line of the drop, about 10 px too far east, so that no second line runs close beside it.

# Third regeneration run of 2026-12-31, round r0

- **ticket-2026-12-31**, checked and done. The ledge along the planks (`ledge-43`) is gone: the planks are about 0.8 yalm above the rock, and the game map draws nothing there (W-05). This takes back F005.
- The pool at the south end of the low rock is cut out of the floor, with its edge as `wall-48` and the cave wall. The decorator fills it.
- **F011**, partly: the finding asked for a pond over the whole low rock. I drew only the part where the data has water; the rock north of it is a little higher and has no water mark.
- **F012**, fixed: the floor in H-7 follows the shore `wall-41`. The decorator has to move the edge of the fill too.
- **central-steps-ledges**, **east-steps-ledges** and **hollows-with-water**: drawn in earlier runs, unchanged but for the floor edge of F012.
- `svgq finish`: exits and doors are open. It still names the free end of `ledge-45`, which is meant, and 24 low drops without a line, up to 1.4 yalm, as many as before this run.

## Unsure
- Where the pool's north shore lies. The water data stops at about y 768, where the height map ends too. The question to the editor stays in the handoff.
- I cannot see the drawing of map 176/3 here. That it has a small pool and no ledge is taken from the remark, and the two pools may differ in shape.
- The data has an unseen wall along a short part of the planks' edge, and the low rock counts as out of reach. Without the ledge the map no longer shows that.
