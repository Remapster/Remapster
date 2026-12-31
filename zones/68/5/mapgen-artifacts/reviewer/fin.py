import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="Both new remarks are on the map: a small red arrow stands in the way out to map 68/3 and one in the north-east junction to map 68/2, each clear of the walls. The ledges and arrows at the four ramps are still there. All ways are open, the lines join, and nothing new was found."
d['remarks']={"decorator:way-to-map-3-arrow":"followed","decorator:way-to-map-2-arrow":"followed"}
d['coverage'].update({"J-8":"the new red arrow one-way-j8 stands in the open junction, points up to the right between the two fading walls and touches neither; the rock between the ways is closed; clean","J-9":"the south way joins the east tunnel, whose south end closes as a dead end; clean"})
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write('''# Review r0 of map 68/5, Aydeewa Subterrane, regeneration ticket #1010

Looked at all 12 cells. Both new remarks are followed, nothing from earlier runs got lost, and there is no new finding.

## Checks

- way-to-map-3-arrow: one-way-f9 stands in the way out in F-9, K 0.4, turned 125. It is about 2 px off the spot the remark names, so that the red touches neither wall. At zoom 12 the red is clear of both; only its light border comes close to them. No ledge, as asked.
- way-to-map-2-arrow: one-way-j8 stands in the junction in J-8, K 0.4, turned -45, one arrow for both ways. It is about 3 px off the named spot, for the same reason, and clear of both fading walls. No ledge, as asked.
- passage-mouth-arrows and passage-mouth-steps, from the earlier runs: the three ledges and arrows are still there, and so are ledge-6 and one-way-h8 in H-8, which the roles added.
- reach, doors, labels and leaders: nothing found.
- lint: two loose ends, ledge-1 at (819, 1040) and ledge-2 at (834, 1069). Both are meant: the slope is gentle there.
- drops: 22 without a line and 1 with a line just off. By their places, those in the printed list are trunks, plants, the cave wall's foot and the ruin's platform, as the handoffs say. I did not check each in 3D.
- decor-check: ruin-fill on the cave wall, settled with F001.

## Routes

- North ramp (68/2), G-7, down the step into the west cavern: clear, one way down.
- East ramp (68/2), G-8, down the step into the west cavern: clear, one way down.
- West cavern to the west passage (68/3), F-8: open.
- West cavern to the south-west passage (68/3), F-9: open, now with its arrow: one way out.
- West cavern onto the bank, F-8 to G-8: up from the west between the lines, then round by the south; clear.
- West ramp (68/2), H-8, down the step into the east cavern: clear, one way down.
- South ramp (68/4), I-9, down the step into the east cavern: clear, one way down.
- East cavern by the north way, I-8 to J-8, and by the south way and east tunnel, I-9 to J-9 to J-8, to the junction of 68/2: both open, now with one arrow for both: one way out.
- East tunnel south to its end, J-9: a dead end, closed.

## Unsure

- The two new drops lie past the end of this map's data, so I could not measure them. I rely on the tries in the game that the remarks quote.
- I have not seen maps 68/2 and 68/3. Their ledges and arrows at these two places, and the other side of the ramps on 68/2 and 68/4, should match (Z-01).
- In 3D the junction in J-8 goes on both north and east. The one arrow points between the two, as the remark asks.
- Of the four ramps only G-7 was tried in the game. At H-8 the simulated walker finds some way back up; if the editors want only their three, ledge-6 and one-way-h8 go together.
- A player may take the small rings of the twelve pillars for holes. They are true to the data.
''')
