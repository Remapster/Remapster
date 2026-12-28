import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="A clean cave map: the tunnels, chambers, dead ends and all seven door openings match the data and the game map, and it adds the walkable floor the game map leaves out. The five ledges stand on real drops. What is left concerns the two red one-way arrows, which are large for these narrow tunnels and grey the walls round them, and some small blemishes."
def f(role,cell,box,ids,sev,cat,title,text): return dict(role=role,cell=cell,box=box,ids=ids,severity=sev,category=cat,title=title,text=text)
d['new']=[
f('compose','H-7/b3',[974,884,1016,990],['one-way.west','one-way.east','wall-1','wall-5','ledge-1','ledge-2'],'medium','readability','The one-way arrows grey the walls and cover the narrow tunnels',
 "The light border of both red arrows lies over the walls and the ledges and turns them grey for about 100 px, so the tunnel sides look like the paler lines of a part nobody can reach, and the ledge is faint just where the arrow crosses it. A halo may lighten fills, but no line (L-06). The head is about 29 px wide in tunnels 10 to 14 px wide and hides both walls, so it has no room around it (E-09). Right: walls and ledges keep their full ink beside the arrow, and on narrow ways the arrow is smaller. The decorator has only the one size of the stencil, so this is for the editors. Also in: I-7, H-8, I-8."),
f('decorator','H-7/a2',[984,884,1128,992],['one-way.west','one-way.east'],'low','correctness','The tails of both one-way arrows start on the wall',
 "The tail of one-way.west starts at about (987, 889), on wall-1, and that of one-way.east at about (1116, 889), on wall-5. The tail should start on the upper floor (E-09), which lies between x = 988 and 999 in the west and x = 1117 and 1126 in the east there. Move each a few px east along its ledge: an anchor of about (997, 922) in the west and (1124, 929) in the east puts the tail on the floor and keeps the tip between the walls. Direction and size stay. Also in: I-7."),
f('cartographer','H-7/c1',[1020,856,1028,872],['wall-12','wall-13','wall-14','wall-15','wall-8','wall-9'],'low','readability','Three doors show only one jamb',
 "At the doors _1t8 (1024, 864), _1t9 (1056, 1024) and _1t0 (1184, 704) one jamb stands out as a small square and the other is lost in the wall line: wall-13, wall-15 and wall-9 reach only 1 to 2 px from it. The door reads as a stray tick on one wall, not as a narrow opening (R-06). The openings are now 7 to 8 px where the door measures 6.4 px, so there is room to bring the hidden jamb in by up to 1 px, or to bend the wall in to it, without making the opening narrower than the door. Also in: H-8, I-6."),
f('compose','I-6/c1',[1150,728,1158,744],['floor-1'],'low','design','Darker edge across the open tunnel mouth',
 "The darker edge of the natural ground also runs down the open end of the tunnel at x = 1152, between (1152, 730) and (1152, 742), so the mouth looks closed by a faint band. There is none across open mouths (F-01). Right: the floor keeps its plain tone up to the cut."),
f('data','I-5/b4',[1120,670,1146,686],[],'low','correctness','Marker map_d lies off the floor',
 "The brief says that the drawn floor must hold the marker map_d at (1127, 678), but the floor ends at x = 1140, where the 3D view shows a closed rock wall. The drawing is right as far as the data goes. Check whether the marker's position is right, or whether it stands for a way on from this dead end that the data does not name."),
]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 65/2 (Mamook)

The walls, chambers, dead ends and doors follow the data, and the layout is that of the game map. All 19 cells were looked at. No finding is medium or worse for a role; the medium one is for the editors (compose).

## Unsure

- **Arrows.** The stencil has one size, and these tunnels are about 12 px wide. Whether a smaller arrow is allowed is for the editors.
- **Ways in and out.** The data names no exit or passage. The tunnel at (1152, 736) is cut open and leads on to nothing the data has. The marker map_d stands 13 px outside the dead end at (1140, 672). Either may be a way to another map; no label was asked for, as no file names one.
- **One-way drops.** The slope at both ledges is about 3 yalm high and about 70 degrees steep, from wall to wall. That fits a drop people can only go down, but it was judged from the heights and not tried in the game.
- **Loose ends in lint.** ledge-3, ledge-4 and ledge-5 end in the open where a ramp runs round them, and wall-1 ends at the cut mouth. All are right.
- **Low steps.** The four drops without a line (1.2 yalm, at most 2 yalm long) are parts of soft slopes inside chambers. None needs a line.
""")
