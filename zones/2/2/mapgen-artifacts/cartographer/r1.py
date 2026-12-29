import json,re
p='scratch/notes.py';s=open(p).read()
s=s.replace("so its cliff line is pale (F-03, data-unreached). Its shore stays a full line, because it is also the edge of the river (S-04), as on the game map. The island is meant.","so its cliff line and its shore are both light (F-03, data-unreached), as on 2/1. The outer shores of the river stay dark. The island is meant.")
s=s.replace("The way to map 2/1 on the low west bank. ","The low west bank runs on to North Bank on map 2/1. Nobody can reach either, so the shore and the back are light on both maps (F-03, Z-01). ")
s=s.replace("and at y 1184 in the south-east.","and at y 1220 in the south-east. The last 36 px of the south-east shore, past the end of the data at y 1184, follow a 3D view of the zone.")
s=s.replace("Calling","Calling")
i=s.index("open('out/report.md'")
s=s[:i]+'''open('out/report.md','w').write("""# Report, map 2/2, Carpenters' Landing, r1

## Findings
- F001, fixed: `wall-tbeb37`, `wall-tdd7a0` and `wall-t0e072` now have `data-unreached`, so the west and east banks have light lines, as on 2/1. The walkable data of this map agrees: the west bank joins neither the landing nor anything else here.
- F002 is the decorator's, but it also asks for the east shore to go on past the passage. That shore is a wall, so `wall-4` now runs on to y 1220.

## Drawn (from r0)
- The San d'Oria valley, with the gatehouse and its passage as the exit.
- The rock tunnel to the landing, as a covered way. The game map leaves it out.
- The North Landing with its dock, and the shelf to the small headland.
- The west and east banks, which nobody can reach. The game map leaves both blank.
- Both shores of the river, one line each. The ledges on the northern arm have no floor.

## Moved or left out on purpose
- Broken traced lines were joined and simplified. Lines on cliff tops, at the straight ends of the terrain, and round trunks, rocks and bushes were left out.
- The drops still listed by the check are, as far as looked at, trunks, plants, rocks, cliff slopes and the cut edge of the gate passage.
- The dock and the shelf are 1 to 2 px wider than in the data, so that their floor shows.
- The door _02u has no opening: it belongs to the ferry.

## Unsure
- This map has no measured data past y 1184. The west bank's shore there follows the game map; its cliff side and the end of the east shore are by eye from a 3D view.
- The last 16 px of the north-west shore follow the game map, as the data stops there.
""")
'''
open(p,'w').write(s)
json.dump([{"id":"F001","reply":"fixed","text":"All three walls have data-unreached=\"1\" and are light in the preview, like the banks on 2/1. The walkable data of this map agrees: the west bank's floor starts at (1133, 1088), the landing's shelf ends at (1120, 1072). wall-tb2429, wall-4 and wall-t6fb37 stay dark.","changed":["wall-tbeb37","wall-tdd7a0","wall-t0e072"]}],open('out/replies.json','w'),indent=1)
