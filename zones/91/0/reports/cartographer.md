# Rolanberry Fields [S], map 91/0: cartographer, r0

The drawing of the last run goes on, with only the changes below.

## Remarks

- **partings-ledge-closed**: done. `ledge-4` runs from the west wall to the east wall by the points given. The basin of Fountain of Partings is cut off from the fields, so `svgq.py reach` calls the exit in D-11 not reachable. That is meant.
- **ledges-to-the-cliff**: done. All 14 ledges run on by the points given and end on the cliff line. The ends and the opening that the remark wants open are open.
- **crystal-chain-walls**: done, with two things to know.
  - The ids are `wall-905` to `wall-908`, in the order of the remark. Compose refuses `chain-wall-1` and the like: it takes only `wall-`, `ledge-` or `floor-` and a number.
  - Four ends meet the rock wall. The second line stops on the wall at (1432, 971) and not at (1436, 979), which lies in the rock behind it. The north end of `wall-908` stays at (1388, 1289), 10 px short of the cliff line: see Unsure.
  - `ledge-25` to `ledge-33` are gone.

## Findings

- F014: the three field walls have their full length.
- F002 was about the outlines of the ridge in K-7. They are gone by the remark, so nothing can cross there.
- F004 and F005 stay fixed. `ledge-5` in F-10 now meets the cliff in the north, by the remark; its south end is open, so people still get round it.

## Kept from earlier runs

- The ponds are holes in the floor with no line, for the decorator.
- The coast comes from the game map, as the data has no sea. That map is only 512 px wide, so the coast may be a few px off.
- Market Bridge is on the game map only. The bridge to Sauromugue Champaign follows the angle of the data.
- No room is drawn: the floor behind door _2j1 is the hollow inside of the fort wall.
- The short spurs of the four pieces of fort wall are left out.

## Unsure

- **The north tip of the ridge in K-10** (`wall-908`). In the height map and in 3D a strip of grass about 3 yalms wide leads round it, at a slope people can walk. Joined to the cliff there, the line would shut off all the ground in K-11 east of the ridge. I left it open; nobody has tried it in the game that I know of.
- **The south end of `wall-907`** at (1471, 1107) is open too: the ground between it, the cliff and the gate is flat.
- **ledge-4 as a drop.** The basin lies about 3 yalms above the fields, and by the data people can drop down but not come back. I told the decorator; whether it works in the game is not tested.
- `svgq.py doors` still says "no line" for nine doors: each gate is an opening between two towers or wall ends.
- `measure.py drops` still lists many short drops, such as the sides of the gun platforms, the stairs of the fort wall and the sides of the crystal ridges. I did not look at each one again.
