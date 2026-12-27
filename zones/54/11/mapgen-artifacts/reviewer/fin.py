import json
p='out/review-delta.json'; d=json.load(open(p))
def f(role,cell,box,ids,sev,cat,title,text): return dict(role=role,cell=cell,box=box,ids=ids,severity=sev,category=cat,title=title,text=text)
d['summary']="The map is close to done: reef, caves, shores and the three wrecks sit on the data, every way is open and it reads as drawn by hand. Two things need work: the way past the exit to Caedarva Mire turns north while its arrow points west, and a rock column that the game map shows in the west is missing. The rest is small."
d['new']=[
f('cartographer','F-6/a1',[717,688,762,749],['floor-28'],'medium','design','The way past the exit turns north, the arrow points west',
 "floor-28 follows the whole tunnel behind the exit: west, round a bend at 720,735, then north to 736,688 (also in: F-5), where it fades. The arrow and the name Caedarva Mire lie to the west, so the way seems to lead somewhere else than the arrow. The game map draws the way only to about x 745, going straight west, and E-02 asks for no more than the game map draws, or a short piece of at least 32 px. Right: end floor-28 at about x 728, straight on to the west between y 729 and 743, without the bend and the part to the north."),
f('decorator','E-6/d2',[586,716,762,756],['exit.zone_line:z1ia'],'low','design','The exit arrow starts far from the end of the way',
 "The tail of the arrow is at 670,736. The drawn way bends off at x 717 and ends at 736,688, so there is an empty gap between the two. E-05: the arrow starts where the drawn road ends. When the way past the exit is cut to about x 728 (finding on floor-28), start the arrow close to that end and move the name along with it."),
f('cartographer','E-7/d2',[681,875,697,892],[],'medium','missing','The rock column at 688,884 is missing',
 "A rock column stands at the northwest corner of the cave pool and reaches the roof. The game map draws it as a ring at about 688,887, the twin of the one drawn as wall-27. The trim cuts it off, so the texture shows plain floor there, but the height map keeps its outline (x 681 to 696, y 876 to 891) and the 3D view from 715,870 to the southwest shows it standing. Right: a closed natural outline round it, as wall-27 has, with no floor inside, and the way west of it left open."),
f('cartographer','G-6/c4',[913,786,936,802],[],'low','missing','Small rock columns in three caves are not drawn',
 "At the fork two of three columns are missing: at 918,798 (wall-t36e8f in walls.svg) and at 931,790. Only the largest, wall-tb98fa, is drawn. Each is about 8 by 7 px, some 15 square yalms, so above the 9 of W-08, and people walk round them. The two column caves have the same: the fourth, western column at about 719,1385 and at about 848,1449 is missing, while its three neighbours are drawn. Also in: F-11, G-11. Right: a small closed natural outline round each of these four."),
f('decorator','I-7/d2',[1184,860,1221,898],['wreck-north.hatch-1','wreck-north.hatch-2','wreck-west.hatch-1','wreck-west.hatch-2','wreck-south.hatch-1','wreck-south.hatch-2'],'low','readability','The flat hatches on the wrecks look like obstacles',
 "The six hatches are gratings that lie flat in the deck: the data has walked floor over them and the height map shows no step. Filled with the paper colour and with a strong outline they read as boxes people walk round (R-05). Right: the outline alone, with the deck's floor showing inside. Also in: G-8, H-9."),
f('cartographer','I-7/c2',[1174,883,1184,892],['floor-5','floor-16'],'low','correctness','A crumb of floor lies on the water beside the plank',
 "At 1177,885, beside the plank from the north wreck to the rock in the southwest, a small piece of natural floor pokes out over the shore line onto the water. Right: the floor ends on the shore line there, and only the plank crosses to the hull."),
f('cartographer','J-9/c3',[1288,1150,1330,1188],['wall-59','wall-60'],'low','missing','The shore line has gaps between the two ways to 54/10',
 "wall-60 ends cut off square at 1291,1173, and from there to 1290,1186 water meets land with no line. In the same way there is no line from 1318,1154 to 1328,1153, where wall-59 begins with a square end. The game map draws the shore without a break (W-13). Right: wall-60 runs on to the west side of floor-27, and wall-59 to the north side of floor-26, so that the shore is one line up to each way."),
]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 54/11 (Arrapago Reef)

All 54 cells looked at. Seven findings: two medium, five low.

Unsure of:

- **North reef.** The game map draws its eastern part as plain floor that joins the south. The 3D view shows a cliff straight into the water at 1120,675, so I take the pale lines as right. Not walked in the game.
- **The way past the exit.** The tunnel really does turn north behind the exit. I ask for the game map's short piece to the west, so that way and arrow agree.
- **Cave ramps.** That people can walk both ways round the rock at ledges 12 to 15 is read from the height map, not walked.
- **Drops.** The two tallest drops the tools list, at 1229,911 and 889,936, are bowsprits. Of the long list after them I looked at the places in the cell pictures, not at each line on its own.
- **East coast.** It belongs to map 54/10 and was drawn by eye; I compared it with the game map only.
""")
