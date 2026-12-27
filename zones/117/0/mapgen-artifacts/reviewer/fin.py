import json
p='out/review-delta.json'; d=json.load(open(p))
c=d['coverage']
c['H-7']="land bridge at (977, 845) clear, road light; the left foot of rock-mid-3 touches the wall"
c['E-8']="way round the rock open and light, high ground; left foot of rock-southwest-1 is about 1 px off the wall"
c['H-9']="foot of the road as on the game map; the small west peak of pass-north-1 is about 1 px off the wall"
c['F-9']="ways round the south tip of the rock open; feet of rock-southwest-4 and -5 have about 2 px of clear paper"
d['summary']="The map reads well: every way and all four exits are open, and the walls, land bridges and covered ways fit the data. The four exit labels and Crag of Mea stand where the remark asks, and the road is now a light band through the whole channel. One blemish is left: three other mountains touch a wall or nearly do."
d['remarks']={"decorator:labels-as-before":"followed"}
d['new']=[{"role":"decorator","cell":"H-7/d4","box":[683,913,1084,1200],"ids":["rock-mid-3","rock-southwest-1","pass-north-1"],"severity":"low","category":"design","title":"Three mountains touch a wall or nearly do",
"text":"The tip of the left foot of rock-mid-3 lies on the wall of its rock at about (1051, 945). The left foot of rock-southwest-1 ends about 1 px from the wall at (683, 1077), and the small west peak of pass-north-1 stands about 1 px below the wall at (1001, 1191). Right is about 3 px of clear paper, as the five mountains of F004 have it now. Make rock-mid-3 about 8 % smaller with its peak where it is, as a shift would bring it against rock-mid-2 or rock-mid-6. Move rock-southwest-1 about 2 px east and pass-north-1 about 2 px south. Keep all three. Also in: E-8, H-9."}]
d['changes']=[
{"id":"F003","status":"fixed","why":"The road is now a light band between the ledges too, from (845, 588) to (992, 1052), lighter than the ground beside it. It is broken only at the four land bridges, where it runs below."},
{"id":"F004","status":"fixed","why":"Looked at closely: all five mountains are there, and each foot has clear paper to its wall and to the next mountain. The two in the northwest rock are smaller and stand apart."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, Tahrongi Canyon (117/0), regeneration ticket #402

The map is in good order. The remark labels-as-before is followed: the anchors, offsets and arrows of the four exits and the leader of Crag of Mea have the values it gives, and Ahropahgo Pass is at (1082, 1286). F003 (dark road in the channel) and F004 (mountain feet on walls) are fixed. One new low finding for the decorator: three other mountains touch a wall or nearly do.

## Unsure of

- **Arrows beside their ways**: the arrow to Meriphataud Mountains starts about 45 px west of the open end of its way, the one to the Maze of Shakhrami points east from the bend while the way ends open in the north, and the one to Buburimu Peninsula starts about 10 px south of its way. The style guide has an arrow start where the drawn road ends (E-05). The remark gives these places and goes first, so they are no finding.
- **The Crag of Mea is taller than on the game map**, about 205 px against 130, with the same parts, so that it covers its real foot. I let it stand, as in the last run.
- **The three mountains** of the new finding have stood there without a word in the last review. They mislead nobody.

## Looked at and left

- The 12 loose ends lint lists are the free ends of the channel's ledges, where the banks are gentle and people get in and out.
- drops lists 2683 places beside walked floor with no line. I judged them by the cells' pictures and the handoffs on hillocks and the Crag, not one by one.
- The leader of the Crag ends on no drawn floor: it ends inside the Crag, the thing it names, and has no dot, as the remark asks. It crosses the canyon wall once.
- decor-check lists the road on the ledges and the Crag on its foot: both are meant.
- `gone.md` lists nothing.
""")
