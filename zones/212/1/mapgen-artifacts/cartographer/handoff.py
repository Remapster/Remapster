import json
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id'] not in('pits','wall-holes')]
dr=["decorator","reviewer"]
h=[{"id":"corner-ponds","for":dr,"applies_to":{"box":[838,1094,1260,1318]},
"text":"The four hollows in the chamber corners are ponds, not pits: wall-1 (J-9), wall-2 (H-9), wall-3 (G-10) and wall-4 (G-9). Decorator: please fill each closed line with the pond colour, rm-f-pond (S-03). This takes back the older handoff 'pits', which called them dry and asked for no water: the floor data has deep water at the bottom of all four. Each is one closed line without a mark, with no floor inside, so they show bare paper until they are filled. Their side towards the floor now lies up to about 10 px nearer to the corner, as the remark pits-smaller asks; the shelf in front of it is floor on purpose, though walkable.geojson leaves it out."},
{"id":"boulders","for":dr,"applies_to":{"box":[890,1014,1180,1222]},
"text":"New closed outlines round four free-standing boulders, with bare paper inside (W-08): wall-6 at (1144,1021), wall-7 at (1173,1024), wall-8 at (1022,1088) and wall-9 at (900,1214). They are 10 to 15 px across and 3 to 4 yalms high, and people walk round them. They are rock, neither holes nor ponds: no fill. The game map draws none of them, and walkable.geojson runs over them."},
]+h+[{"id":"wall-holes","for":["reviewer"],
"text":"The narrow dark holes high in the chamber walls are left out on purpose, and the wall runs straight past them. The drops that svgq.py finish still lists, the tallest 1.7 yalm, are short pieces at the foot of the rock walls, on the low shelves and in the end chambers, which are not drawn."},
{"id":"wall-shelves","for":["reviewer"],"applies_to":{"box":[1062,1036,1122,1076]},
"text":"The brief lists two strips here as out of reach, along both walls of the tunnel. They are low shelves at the foot of the walls: where they step up more than 1 yalm they are at most about 7 px wide, so they have no line of their own (W-05)."}]
json.dump(h,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write('''# Gustav Tunnel, map 212/1, round r0

A run for a regeneration ticket. There were two remarks and no findings.

## Remarks
- **pits-smaller**: done. The side of the four corner hollows that faces the floor runs through the points the remark gives (wall-1 to wall-4). The sides against the rock stay. The floor goes up to the new line, and the chamber's walls run on along the rock to meet it. The unseen walls in the game's data lie within about 2 px of the new lines.
- **hollows-with-water**: done. The pit mark is off all four, and there is no floor inside. The handoff asks the decorator to fill them with the pond colour and takes back the older word about dry pits. Until then they show bare paper.

## Changed without a remark
- Four boulders on the chamber floors now have a closed outline with bare paper inside (wall-6 to wall-9). The last run left them out as rocks people walk over. Their sides rise 1.4 to 2 yalms at once nearly all the way round, they are 3 to 4 yalms high and 10 to 15 px across, and the rule of 2026-12-30 (W-08) wants such rocks drawn, also where the game map has none.

## Left out on purpose
- The end chambers past the two zone lines, as on the game map.
- The small holes high in the chamber walls.
- The low shelves along the tunnel walls at H-8 and I-8, which the brief lists as out of reach: too narrow for a line of their own (W-05).
- Low mounds, and one small rock about 5 px across at (1215,1083).

## Checks
`svgq.py finish`: lint, reach and doors are OK. Drops is NOT OK: it lists 14 beside walked floor with no line, the tallest 1.7 yalm. By their positions they are at the foot of the rock walls, on the low shelves and in the undrawn end chambers. They were judged from the list, the height map and the pictures, not each one in 3D.

## Unsure
- The boulders: the data of reachable floor runs over them, against the heights and the 3D view. Two were looked at in 3D, the two at I-8 only in the height map and from above.
- The survival guide at (1433,857): in the tunnel, or in the undrawn end chamber beside it. Not looked at again in this run.
''')
