import json
p='out/review-delta.json';d=json.load(open(p));c=d['coverage']
d['summary']="The map reads well: one way leads from the exit to Toraimarai Canal up the tunnel, round the bend and into the cave with the stone platform and its stairs. Walls, platform, exit and label agree with the data. One low blemish: a rock shelf at the outer side of the bend is drawn as plain floor."
c['I-4']="North wall on the rock's edge. The shelf with its point at 1160,485 falls about 0.5 yalm at its edge, then slopes; no line needed."
c['J-5']="Inner wall is right; the mound near 1240,610 rises about 1.5 yalms on slopes people can walk and needs no line."
c['K-4']="The rock shelf inside the bend, about 1.2 yalms high, has no line and shows as floor: raised. The rest of the wall is right."
c['K-5']="East wall lies on the rock. The shelf from y 640 on rises about 1 yalm over several px and can be walked onto from its south part; no line needed."
c['J-6']="West wall is within 6 px of the rock's foot. The shelf at wall-tc7fa2 has a steep edge for little more than 1 yalm of its length and slopes on both sides; rightly left out."
c['K-6']="East wall lies on the rock's foot; the shelf at b1 to b2 falls about 1 yalm over several px and can be walked onto. Clean."
c['J-7']="West wall on the rock's edge; the mound near 1300,890 is about 1 yalm high with sloping sides and needs no line."
c['J-11']="West wall on the rock; the way to the exit is open. The shelf at wall-te9e57 is steep for only about 1.4 yalms of its length and slopes elsewhere; rightly without a line."
c['K-11']="East wall on the rock; the shelf beside the arch falls about 0.9 yalm on a short slope and needs no line."
d['new']=[{"role":"cartographer","cell":"K-4/a3","box":[1336,504,1380,580],"ids":["wall-1","floor-1"],"severity":"low","category":"missing",
"title":"The rock shelf at the outer side of the bend has no line",
"text":"Between wall-1 and the tunnel's floor lies a rock shelf that the map shows as plain floor. In the height map its edge runs by about 1340,526, 1354,546 and 1367,563 to 1372,574. There the ground jumps from -11.1 to -9.9 yalm within 1 to 2 px, for about 4 yalms of length; mg view from 1315,560 at yaw 45 shows a rock face with a flat top. The shelf is up to about 17 px wide, so W-05 asks for its line, and by the heights nobody gets onto it from either end. The floor data runs across the edge, but it fills narrow steep strips in (W-05). It is not among the shelves of the handoff low-mounds. Right would be: wall-1 and the edge of floor-1 follow the foot of this shelf, as they do at the outcrops in K-8 and K-10, and join the present line at both ends. Also in: J-4."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of 170/0, Full Moon Fountain

One finding, low, for the cartographer: the rock shelf at the outer side of the bend (K-4) has no line.

## Routes

- Exit to Toraimarai Canal to the stone platform: K-12, J-12, J-11, up the tunnel through J-10 to J-6, round the bend at J-5 and J-4, west by I-4 and H-4 into the cave, up the stairs at G-4 to F-4. Open all the way; the exit has its arrow and name. Raised: the shelf at K-4. Cleared up: the two outcrops at K-8 and K-10 read as rock, and their lines follow the foot.
- Stone platform round the cave and back to the exit: F-4, down the stairs at G-4, round the platform by F-3, E-4 and F-5, back by H-4. The platform's edge is closed but for the stairs. Its drops have no red arrow, rightly, as the stairs lead back up in the same cave (E-09).

## Checks

- reach, doors, labels, leaders and decor-check: nothing to look at.
- lint: the two loose ends at the foot of the platform's stairs are right (W-05).
- drops: the two it lists lie in the stone passage past the exit, which is left out (E-02).

## Unsure

- The shelf at K-4: whether people get onto it was judged from the heights, not tried in the game.
- Low shelves without a line at J-6 (1275,746) and J-11 (1273,1406) fall about 1.2 yalms for a little over 1 yalm of their length. They were left as they are, as their other sides slope.
- No fountain is drawn, although the zone is named after one. The pictures show none, and there is no game map to compare with.
- The line under the title says "Map #1 - South Entrance". It comes from the data and was not checked: nothing in the sandbox gives this map's name.
""")
