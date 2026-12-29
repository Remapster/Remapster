import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The map has the layout of the game map: every hall, corridor and turn is there, all five doors are open, and the walls join. Stairs and teleporters add what the game map leaves out. Only a small inconsistency in the hall columns is left."
d["coverage"]["H-7"]="hall with centre column (one of four drawn, see the finding), door frames of the north corridor open, walls join; the 1.4 yalm drops listed here are the round feet of corridor columns, which need no line"
d["coverage"]["G-7"]+="; the drops listed at the corridor columns are their round feet, no line needed"
d["new"]=[{"role":"cartographer","cell":"H-7/c2","box":[1019,891,1029,901],
"ids":["wall-ta46e2","wall-td0bf3","wall-t404e4","wall-t2ac73"],"severity":"low","category":"design",
"title":"Centre columns are drawn in four halls and left out in eight like them",
"text":"The small rings wall-ta46e2 (1024, 896), wall-td0bf3 (768, 1024), wall-t404e4 (1152, 1152) and wall-t2ac73 (896, 1280) are columns. In 3D the halls at (896, 896), (1024, 1024) and (1024, 1152) have a column up to the ceiling in the same place, on a wider round base with more posts round it, and they have no ring; the decorator's handoff column-bases names eight such halls. So a player reads the four rings as something special, or as a small hole. The game map draws no column in any hall. Right: take out these four outlines and leave plain floor there, so that all twelve halls look alike. They are only just over the 9 square yalms of W-08, and nobody loses a way by it. Also in: F-8, I-9, G-10."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 74/1, Arrapago Remnants

The map is clean. All 18 cells were looked at. There is one finding, of low severity: centre columns are drawn in four halls and left out in eight others.

## Checks

- lint, doors, labels, leaders and decor-check found nothing.
- reach names one island. The map has no exits, so that is right (handoff no-exits).
- drops lists 48 places with no line, up to 1.4 yalm. The one viewed closely in 3D, at (952, 818), is the round foot of a corridor column. The others have like sizes and places and were not each viewed.

## Unsure

- Columns: W-08 lets a column over 9 square yalms be drawn, and these four are about 12. The finding rests on the eight other halls, not on that rule. Three of those eight were viewed in 3D.
- Height: neighbouring halls differ by about 4 yalms, but one step of tone is 15, so only the low north corridor is darker. The stairs show the climbs. An editor may want more difference.
- Blind niches and dummy doors: they are drawn as wall on the surveyor's word and the game map's. They were not viewed in 3D in this review.
""")
