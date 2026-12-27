import json,pathlib
o=pathlib.Path(__file__).resolve().parent.parent/'out'
p=o/'review-delta.json'; d=json.loads(p.read_text())
d["summary"]="The map is clean and close to the game map: every hall, chamber, basin, teleporter platform and exit name of the game map is there, at the data's place. Ways are open, walls join, and the parts without a way on foot are meant. The one fault is small: short free line ends are cut off square, which is for compose."
d["new"]=[{"role":"compose","cell":"F-5/c4","box":[730,666,778,714],
"ids":["ledge-1","ledge-2","ledge-3","ledge-4","ledge-5","ledge-6","ledge-7","ledge-8","ledge-t86aa8","ledge-tb3fba","ledge-t0daaf","ledge-t05f8d","wall-2","wall-3","wall-5","wall-6"],
"severity":"low","category":"design","title":"Free ends of the platform and ramp sides are cut off square",
"text":"The two side lines of each teleporter platform end in the open at full width with a square cut, as at (774, 698) and (762, 710). W-10 asks for a line that ends in the open to taper to a point. The lines themselves are right in place and length, so nothing needs redrawing: the taper is missing in the finished map. Right would be a short point at each free end, perhaps shorter than the usual 28 px, as the sides are only about 15 px long. The same at the ramp sides in the entrance halls, as at (627, 1461), and at the far ends of the two shut side corridors, as at (743, 1440). Also in: D-6, E-6, K-6, L-6, D-8, E-8, K-8, L-8, J-5, J-6, F-6, F-9, F-10, J-9, J-10, E-11, K-11, F-11, J-11."}]
p.write_text(json.dumps(d,indent=1,ensure_ascii=False))
(o/'report.md').write_text("""# Review r0 of 178/2, The Shrine of Ru'Avitau

All 78 cells looked at. One new finding, low, for compose: free line ends are cut off square (W-10).

## Unsure

- **The high ledge in the two entrance halls** is left out. It lies 10 yalms up along the walls, and in the 3D view it reads as a cornice. F-03 would draw a whole part nobody can reach in paler lines; I agree with the cartographer that this one hides walked floor and is no such part. The editors may see it otherwise.
- **The basins' edge** is a wall line of 3 px, not the thin water edge of S-04. I left it: the basins lie in the chambers' walls, behind a rim with a drop of 3 to 4 yalms, so the line is wall and ledge too.
- **The basins' colour** is the greener one of ponds; the game map has them blue-grey. S-03 knows only two water colours, and a small still basin is nearer to a pond.
- **The bends at the two north passages** have rougher walls than the rest. The stone is the same as in the built corridors, so I left them built.
- **The two doors in the central way** are about 22 px wide in a way of 28 px. Their posts are not drawn. They are under 1 yalm a side, which W-07 lets go.
- **How people reach the parts without a way on foot**: by the teleporter platforms, as the roles infer. Nobody has checked it in the game.

## Checked and fine

- reach: only the places the handoffs call meant.
- doors _4yu and _4yv: panels on free posts in the middle chamber, not openings.
- drops: what is left are the high ledge, feet of leaning walls, the platforms' side ornaments and the niches in the halls' north wall.
- labels, leaders, decor-check: clear.
""")
