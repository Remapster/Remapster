import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The five islands, their gaps, the three gates and the way to the Spire of Holla are drawn true to the walkable floor, closed and joined, and the Spire stands where the game map has its dark blot. Every way is open. Only two blemishes are left, both on the free-standing ruined walls."
d['new']=[
{"role":"compose","cell":"L-10/d4","box":[1590,1318,1604,1348],"ids":["wall-2","wall-3","wall-4","wall-5","wall-6","wall-7","wall-8","wall-9","wall-22","wall-23","wall-24","wall-25","wall-26","wall-27","wall-28","wall-29","wall-30","wall-31"],"severity":"low","category":"design","title":"Free ends of the ruined walls: some square, some tapered",
"text":"W-10 asks that a wall line ending in the open tapers to a point and is never cut off square. On the ruined walls most free ends are square, a few are tapered: wall-29 has a point at its north end and a square south end, wall-27 a square top and a tapered foot, wall-8 a square left end and a right end that steps down to a thin point. Side by side they look like a mistake. Right would be one treatment for all free ends of these short lines, with no step where the taper starts. Also in: F-6, F-7, G-7, J-9, J-10, K-10, L-11, M-10."},
{"role":"cartographer","cell":"E-6/d3","box":[668,793,690,801],"ids":["wall-2","wall-26"],"severity":"low","category":"missing","title":"Two ruined walls left out though as long as drawn ones beside them",
"text":"The height map has a ruined wall, 2 to 3 yalms high, from about 670,797 to 687,797. It is 17 px long, about as long as wall-2 (19 px) to the east of it, which is drawn. In J-10/a1 another stands from about 1219,1225 to 1219,1238, 13 px long, beside wall-26 (12 px), which is drawn. Right would be to draw these two as well, as rm-s-wall_built, so that the same length is treated the same way. The shorter ruins elsewhere can stay out."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 16/0, Promyvion - Holla

All 65 cells were looked at. The outlines were also compared with the walkable floor by a small script: no walkable floor deeper than 4 px is missing from the drawing. The map can be used as it is; two low findings are left, on the ruined walls.

What I am unsure of:

- **The gaps in the islands.** By the letter of W-12 the seven closed gaps could be pits with a brown fill. The cartographer left them as paper on purpose, as the game map shows them like the emptiness outside. I agree and raised no finding; the editors may want to decide it for all Promyvion maps.
- **The label Spire of Holla.** It is 151 px from its arrow and has no leader, where N-10 allows about 80 px. It stands right beside the Spire it names and there is no room nearer to the arrow, so I left it.
- **The exit arrow** lies in the drawn way and not past its end (E-05), because the Spire stands right there. I left it.
- **The ruined walls.** The game map shows none of them. How many to draw is a matter of taste; I only ask that walls of the same length are treated the same way.
- **The signs in the three gate ends** are not on the game map. They stand on real structures and explain the dead ends, so I left them.
- **The receptacles** (memory streams) have no sign on the map. The game map has none either.
""")
