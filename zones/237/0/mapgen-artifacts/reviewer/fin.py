import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({"K-9":"southern Cannonry has the same too small circle, its front walls stand loose","L-9":"gun ports, wall bend and leader right, nothing else here",
"G-8":"both ways onto the lab's platform are hard to see, and a bare patch north of the lab's door has no line; lifts and sunken room right"})
d['summary']="A clear map, close to the game map: every hall, room, name and the exit is there and can be reached. The two Cannonries are drawn too small for the walls round them, and the ways onto the platform before Cid's Lab are hard to see. The rest are blemishes."
def f(role,cell,box,ids,sev,cat,title,text): return dict(role=role,cell=cell,box=box,ids=ids,severity=sev,category=cat,title=title,text=text)
d['new']=[
f("decorator","K-7/d3",[1420,878,1484,942],["cannonry-north","cannonry-south","gunports-north","gunports-south"],"medium","correctness","The Cannonry circles are smaller than the towers",
"The gold circles have a radius of 23 px, which is only the room inside. In the upper texture the tower with its wall reaches about 29 px from (1452,909), east to x 1481. On the game map the two deck walls and the ramp's side walls run into the gold circle. Here a bare ring of floor lies between the gold and wall-tcece9 and wall-t8b6a5, so these walls stand loose and bent beside it. Right: a radius of about 29 px round (1452,909) and (1452,1139), so that the gold meets the front walls and covers the bends beside it, with the gun ports starting at the new edge. Also in: L-7, K-9, L-9."),
f("cartographer","G-8/b2",[886,992,906,1056],["wall-te8c28","wall-t6506a","wall-t24464","wall-tfa76e","wall-t833e9"],"medium","readability","The ways onto the platform before Cid's Lab look shut",
"The platform at 10 yalms before door _6l5 is entered from the walkways through two openings, x 892 to 900, at y 998 and y 1050 (upper texture and heights: a threshold there). They are the only ways to the lab. On the map each gap is about 5 px between the thick line ends, and the dashed wall of the hall below, at x 898, puts a dash right in it, so both read as closed. Right: both openings clearly open at their full 8 px between the line ends, and no dash of wall-tfa76e or wall-t833e9 inside them; leave out that short piece of the lower wall there."),
f("cartographer","G-8/c2",[908,997,922,1016],["floor-13","floor-29","wall-t24464"],"low","missing","No line at the platform's east edge north of the lab's door",
"Between (910,998) and (910,1014) the platform's floor-13 ends against a small bare patch with no line. In the heights the floor stops there, and the game map draws the lab's west wall on up to the north wall. Right: a wall line from (910,1014) to the wall at y 998. In the south the same edge from (910,1040) to (910,1050) has no line either."),
f("cartographer","I-7/b4",[1058,878,1246,966],["wall-t01064","wall-t69ed0","wall-t46f47","floor-15","floor-17"],"low","design","Walls and floor corners show outside the consulates' circles",
"The many-sided walls under the four gold circles stick out beside the round line on the deck's side, so it looks thick and lumpy, and the corners of the floor show as light triangles on the paper on the far side. Right: only the round line shows. Bring these floors' corners and the wall points beside the circles in to about 39 px from the centres; keep the short walls beside the steps. Also in: H-7, J-7, H-9, I-9, J-9 (wall-ta2d8c, wall-t07939, wall-tc43eb, floor-16, floor-18), and in J-7, J-8 and J-9 wall-td65b0 and wall-t3765a beside the President's Office, 87 px round (1344,1024)."),
f("decorator","F-8/d2",[762,993,836,1060],["room.cid"],"low","readability","Cid's Lab has the faintest lettering of all rooms",
"The label has the type door, 26 px at half strength, while every other room has 34 px. It is the one name on the map that is easily missed. The place in the hall is fine, as the game map's own place would need a leader through the furnace. Right: the type region, as for the President's Office, if it fits between the arches and the lab's rounded wall with 3 px to spare; otherwise say so and it can stay."),
f("compose","E-8/a2",[592,890,730,1156],["hull"],"low","design","The hull's round end comes out with corners",
"decor.svg draws the west end of hull as two smooth arcs. In map.svg the path has become about sixteen straight pieces, and the corners show even at normal size. The circles and furnace-ring stay smooth. Right: keep the arcs, or cut them into many more pieces. Also in: E-7, E-9, F-9."),
]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Report, review r0 of map 237/0

Two medium findings: the Cannonry circles are too small (decorator), and the two ways onto the platform before Cid's Lab look shut (cartographer). Four low ones.

Unsure of:

- **Lifts without a label.** E-10 asks for "Elevator". The decorator's handoff says the smallest type is 88 px wide and the free hall about 75 px. I took that reason and raised no finding; the editors may want another way to mark the lifts, as they are the way up from the hall.
- **Cid's Lab.** The label stands in the hall before the lab, not at the game map's place. I accept the place and ask only for a stronger type, if it fits.
- **Exit arrow.** The corridor is open at both ends and only the south one has the arrow. The data does not say which end is meant.
- **The hull's corners** come from compose, not from the decorator's shape.

Checks: reach lists only islands that handoffs call meant. The doors with no line are under gold buildings (R-06) or at the lifts; the wall through _6l5 is on the storey below. The loose ends are parapets, banner walls, the corridor's open ends and walls that end at the gold. I looked at the tallest of the 116 drops only: they are the furnace, the trench, pipes, or lie under the President's Office's gold.
""")
