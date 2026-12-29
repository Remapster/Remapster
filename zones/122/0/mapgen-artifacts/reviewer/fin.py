import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map shows the game map's rings, halls and causeway with their true shapes, and every way people walk is open. Two storeys of the halls are told apart by dashes and read well. What is left are blemishes at the round junctions, the gate and the south edge, and shadows on the wrong side of the halls' ledges."
def f(role,cell,box,ids,sev,cat,title,text): return dict(role=role,cell=cell,box=box,ids=ids,severity=sev,category=cat,title=title,text=text)
d['new']=[
f('cartographer','B-7/d3',[292,900,331,926],['wall-86','floor-77','wall-178','floor-169'],'low','correctness','The covered way at the round junction runs on into the hall',
 "wall-86 goes on past the end of the hall's wall (wall-tdf7a4.1 ends at 315,919) to 306,926, so a loose dash stands on the hall's floor, and floor-77 lies there as a wedge of paper colour on the pale floor. A covered way ends at its mouth (E-08). Right is: wall-86 ends at the wall's end, about 315,919, floor-77 ends on the line from there to the end of the wall on the other side of the mouth, about 296,908, and the hall's floor reaches that line. The same in the east, in N-7/a3: wall-178 past wall-t1d74d.3 to 1742,926, and floor-169."),
f('decorator','H-4/b4',[1008,558,1040,598],['gate-arch'],'low','readability','Dashes peep out beside the sides of the gate-arch',
 "The way through the gate has dashed sides at x 1012 and 1036, from y 560 to 596. The sides of gate-arch lean out to x 1011 and 1037 at y 562, so half of each dash shows beside the solid line and the edge looks frayed. Let the two sides of gate-arch run straight up at x 1012 and 1036 from y 596 to 562; then they cover the dashes. Also in: H-5."),
f('cartographer','B-11/c4',[84,1446,1960,1458],['wall-319','wall-328'],'low','missing','The south edge of the land stops at the rim',
 "The game map draws the straight south edge of the land at y 1452 from about x 84 to x 1960. The data has the same edge: the height map of grounds ends there, and wall-t81a00 is traced along it in the east. On the map wall-319 turns north at x 256 and wall-328 at x 1792, so the land beside the outer halls has no south edge. Add a line of the same kind (rm-s-wall_built, data-unreached) at y 1452 from 256 west to about 84, and one from 1792 east to about 1960. Also in: A-11, N-11, O-11."),
f('compose','B-8/d4',[262,1040,300,1120],['ledge-55','ledge-56','ledge-18','ledge-110','ledge-147','ledge-148'],'medium','wrong',"In the halls the shadow of a drop lies on the walk, not at the drop's foot",
 "The walk round each sunken hall is flat, at about 4 yalms, but has soft dark patches: at 285,1075, at 155,1055, at 105,1200 and beside the dashed lines in D-6/c3. The sunken floor 8 yalms lower has no shadow along the foot of its ledges, for example north of ledge-55 and south of ledge-18, though each is a storey high (H-06). It looks as if the shade is worked out from the grounds or top height map, where the terrace at 12 yalms lies over the walk; galleries has the height people walk on. Right is: an even walk and a soft shadow on the sunken floor along the ledges. Also in: A-8, A-9, D-5, D-6, L-5, L-6, N-8, N-9, O-8."),
]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of Ro'Maeve, map 122/0

All 113 cells were looked at. Every way people walk is open, and the east side mirrors the west. There are four findings: three low, and one medium for compose.

## What I am unsure of

- **Shadows in the halls**: that they come from the wrong height map is a guess from where they lie. That they lie on the flat walk, and not at the foot of the ledges, is plain to see.
- **The diagonal line in each hall**: the game map draws a narrow walk across the sunken floor. The data has only its two broken ends, and people walk between them, so I did not ask for it.
- **The outer rim**: the game map has a short second line near (452, 900) to (395, 985) and its mirror in the east. The map leaves it out. The covered way and the ruin's edge take up most of that place, so I raised nothing.
- **The south edge**: the style guide leaves it open which far edges of the land are drawn. I raised it as low because the game map draws it.

## What the tools list and is fine

- reach: the six chambers with no opening on the drawn level have handoffs, and the undercrofts and galleries pictures bear them out. The walls that cut a data floor stand at the edge of the terraces, which nobody can walk up to.
- doors: _3e2 and _3e3 stand on the open causeway, so there is no line at them.
- drops: the tallest ones listed are the terraces over the alcoves, door frames and the gate's own parts.
- decor-check: the gate stands on the plaza's wall and the fountain's ring meets its basin, as the decorator says.
- labels: the arrow of Hall of the Gods starts past the spire, which keeps the gate whole.
""")
