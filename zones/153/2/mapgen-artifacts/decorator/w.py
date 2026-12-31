import json
p='out/handoff.json'; h=json.load(open(p))
h.append({"id":"falls-ledge-line","for":["reviewer","cartographer"],"applies_to":{"box":[704,704,1344,1042]},
"text":"The north, west and east ways now have a red one-way arrow each, as falls-one-way asks. They cross the steep part (north about y 730 to 742, west about x 730 to 742, east about x 1306 to 1318). The drawing has no ledge line there. F001 says that a one-way fall needs one at its top (W-05); the remark asks for the arrows only. Reviewer, please decide if the cartographer should add it. The two level passages at F-6 and G-10 have no arrow on purpose."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Decorator's report, map 153/2, round r0 (regeneration)

## This round

- **falls-one-way, done**: a red one-way arrow stands in each of the three ways where the streams fall away from the pool, at 0.65 of the full size: north at (1021,735), west at (735,1027), east at (1311,1027). Each points out of the map, with floor free on both sides. West and east stand 1 px south of the named spots, which is the middle of the way. The two level passages at F-6 and G-10 have none.
- The height map agrees: in each way the ground falls from about 16 to 5 yalms, and a strip of about 13 px in it is too steep to be floor.
- Nothing else was changed.

## The map as a whole

- **Game map**: it shows only the outline of the cavern and the title. It names no place and draws no landmark.
- **Water**: the pond with its four streams, with a thin, curved shore line along the banks and the island. No line crosses the north, west and east ways.
- **Landmark**: the great tree on the island, as a canopy stencil inside its trunk outline.
- **Labels**: only the exit, Cloister of Storms, south of the tunnel, with its arrow at the tunnel's drawn end.
- **Stairs**: none. The brief calls the north, west and east ways stairs, but their texture is plain rock without lines across.

## Unsure

- That nobody can climb back up rests on the remark, the markers and the height data; it was not tried in the game.
- The three falls have no ledge line at their top. That is the cartographer's; it is in the handoff for the reviewer to decide.
- The canopy stencil has leaves, the tree in the game has bare boughs.
- The dark rock in the south basin looks like the bed of a waterfall. No falling water was seen in 3D in the earlier run, so none is drawn.
""")
