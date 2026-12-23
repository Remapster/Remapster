import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The plan follows the floor data and the game's map nearly everywhere: corridors, rooms, the ring and its two open drops are there, and walls join. One end is wrong: the north corridor is drawn open at its south end, but in 3D a stone wall about 6 yalm high closes it, as the game's map shows. Three low blemishes are left besides."
d['coverage']['H-6']="north passage's walls follow the floor, but its south end is drawn open where a high wall stands at about 781; the climb shows no tone"
d['new']=[x for x in d['new'] if 'north corridor is drawn open' not in x['title']]
d['new'].insert(0,{"agent":"cartographer","cell":"H-6/b3","box":[984,764,1000,786],"ids":["wall-t1feae","wall-t3dcdf","floor-1","floor-2"],"severity":"high","category":"wrong",
"title":"The north corridor is drawn open at its south end, where a high wall closes it",
"text":"wall-t1feae and wall-t3dcdf stop at y 768, and floor-2 leads on as a faded way to y 782, so a player would climb the whole corridor to walk on south. In 3D the floor runs on level from y 768 to about y 781 and there meets a stone wall across the full width, about 6 yalm high (55.7 at its foot, about 61.8 at its top). Another passage starts only on top of it, too high to walk up to. See it with ./mg view 151/2 --of zone --at 992,772 --height 63 --yaw 180 --pitch -20. The game's map also closes the corridor, at about (992, 782). Right: both side walls run on to y 782 and a wall joins them there, from (986, 782) to (998, 782). The floor to y 782 is part of floor-1, and floor-2 is no way on. The open-ends handoffs of the surveyor and the cartographer count this end among five open ones; the other four, seen the same way in 3D, do go on and stay open."})
json.dump(d,open(p,'w'),indent=1)
open('out/notes.md','w').write("""# Review 1, map 151/2

All 16 cells looked at. One high finding sends the map back: the north corridor's south end is drawn open, but a wall closes it. Three low findings besides.

What the reports list and why it is fine:
- lint: the two free ends of ledge-t4d7e6 flank the ramp to the idol's platform, which stands 1.9 yalm over the room.
- reach: one island, because the map has no zone lines. All floor is connected.
- doors: _47l, _47m and _47n have no line across the way, so they are open.
- drops: four pillar feet, left out as on the game's map. The other twelve have a drawn line just off them.

Unsure of:
- North corridor: the wall's place (y about 781) and height (about 6 yalm) are worked out from 3D views, because this map's height data ends at y 768. The game's map has its line at the same place. From the passage on top one could perhaps drop down into the corridor; the data does not show it, so no one-way mark is asked for.
- Height tone: whether other tone heights are enough, or compose treats the connected floor as one area. Not tried here.
- The two openings in the ring: whether players can jump down is not in the data either.
""")
