import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The deep water of the ticket is now drawn as ponds at every place it names, and at three more by the same rule, with light shore lines and no wall across a way. The ways, passages, ledges, arrows and the door read well. One low finding is raised: three rocks in the pond of the hall are drawn as plain floor."
d['remarks']={
"cartographer:ticket-2026-12-31":"followed: the floor is cut out at all nine places along the water's edge, with light shore lines (data-landing) and no wall across a way; the foot of the seventh drop, the south-west chamber and the pond at (1410,941) follow by the same rule, puddles of about 23 square yalms and less stay floor",
"decorator:ticket-2026-12-31":"followed: all twelve ponds are filled with rm-f-pond up to the shore lines and walls, and the red arrows at the drops stay, at 0.65 of their size"}
d['coverage']['G-11']="door _4w8 open; pond-hall, its spit and islands have light shore lines; cave wall whole; the hall as floor with natural walls is fine, by the reason in hall-floor"
d['coverage']['H-11']="pond-hall fills the hall as the floor data has it, cave wall whole; wall-152, wall-153 and wall-154 are rocks drawn as floor islands, raised"
d['new']=[{"role":"cartographer","cell":"H-11/a2","box":[959,1386,1007,1423],"ids":["wall-152","wall-153","wall-154"],"severity":"low","category":"wrong",
"title":"Three rocks in the pond of the hall are drawn as floor",
"text":"The islands wall-152 (968,1394), wall-153 (975,1418) and wall-154 (1001,1396) are floor inside a light shore line, and the handoffs hall-floor and mounds-out call them low mounds people can stand on. The height map has their rims at about -46.8 and their middles at about -45.9 yalm; the water at their foot is at -48.5 to -47.9 by the brief. So they rise about 1.1 to 1.7 yalm at the rim, over the 1 yalm people can step up, and the 3D view (mg view at 945,1408, height -46.3, yaw 80) shows upright sides all round. People wade round them, so W-08 on the dungeon page asks for a closed outline with bare paper inside; each is over 10 px across. Right would be: these three as closed natural wall lines (rm-s-wall, no data-landing) in the same place, with no floor inside; the hole in pond-hall stays as it is. Against this speaks only that reachable.geojson counts their tops as reached; it counts the two fenced burrows of the big chamber too. Not meant: wall-151 and wall-155, whose rims are only about 0.3 to 1.1 yalm over the water, the spits at the walls, and the three low mounds of the big chamber. These stay as they are."}]
d['changes']=[]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 176/4 (regeneration ticket of 2026-12-31)

All 41 drawn cells looked at. Both remarks (ticket-2026-12-31) are followed: each place the ticket names is a pond now, with light shore lines and no wall across a way. The eight arrows at the drops are at 0.65 of their size. The steps in I-7 are as they were. One new finding, low: three rocks in the pond of the hall are drawn as floor.

## Routes

- 176/1 to the big chamber: M-4, M-5, L-5, K-6, K-7. Open all the way; the pond lies in the south-east and leaves the way west free.
- 176/5 to the big chamber: L-9, L-8. One way, through the water and down over ledge-112; the arrow says so. The pond above and the pond below are parted by the ledge.
- Big chamber to the crossings: K-8, J-8, I-8, H-8. Open; at each crossing a ledge with its arrow shows the way down, into the pond.
- Northern crossings to the west and south-west: H-8, G-8, F-8, E-8, D-8, D-9, D-10, E-10, E-11. Reads well; the ponds have floor beside them or a light shore line, so the way does not look shut. Ends at the pool.
- Crossing H-8 to the big chamber: H-7, I-7, J-7, J-6, K-6. Out over the four ledges, one way to the east.
- Southern crossings: H-9, I-9, I-10 is a true dead end; H-9, H-10, G-10, G-9 is a loop.
- Crossing F-9 to the hall: F-10, F-11, G-11, H-11. Open through door _4w8; the pond fills most of the hall. Raised: the three rocks in it. On from F-10 over the ledge in E-10 to the south-west chamber.

The game map shows neither the ledges, the hall, the way to 176/5 nor any water but the south-west pool. The floor data has all of it, and by W-12 it decides.

## Unsure

- **The rocks in the hall.** By height and shape nobody steps up onto them, but `reachable.geojson` counts their tops as reached. Nobody has tried it in the game. The two lower ones and the three in the big chamber are left as islands. In the last review I kept circles round all 13 mounds; for the low ones I follow the roles now.
- **The south-west pool.** `stops.geojson` has an unseen wall across it, from about (687,1417) to (635,1440). It only parts two pieces of water and no way leads on, so I raised nothing.
- **The hall as floor and not as a room.** It lies behind a door, so a room would be the usual form (R-02). The cartographer's reason, that a room's floor would hide the pond, is good enough for me.
- **The red arrows at the seven crossings and at the way to 176/5.** That people can jump down there is read from the shape of the slopes.
- **The other maps.** I did not compare the water or the passages with 176/1, 176/3 and 176/5; I have only this map.
- **drops** lists two spots without a line, (1098,918) and (732,1312), each 1.1 yalm high and 1.9 yalm long. I took them as too small for a ledge and did not look closer.
""")
