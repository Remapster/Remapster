s=open('scratch/build.py').read()
r=[("{C}1 1 1230,822","A56,56 0 0 1 1216,712 A56,56 0 0 1 1272,768 A56,56 0 0 1 1230,822"),
("{C}0 1 1162,782","A56,56 0 0 1 1162,782"),
("{C}1 0 1034,882","A56,56 0 0 0 1088,952 A56,56 0 0 0 1144,896 A56,56 0 0 0 1088,840 A56,56 0 0 0 1034,882"),
("{C}1 1 886,1010","A56,56 0 0 1 832,1080 A56,56 0 0 1 776,1024 A56,56 0 0 1 832,968 A56,56 0 0 1 886,1010")]
for a,b in r:
    assert a in s; s=s.replace(a,b)
open('scratch/build.py','w').write(s)
import json
O=lambda i,f,t,**a: dict(id=i,**{'for':f},text=t,applies_to=a)
D,V='decorator','reviewer'
h=[
O('two-halves',[D,V],"The map is two separate networks with no way between them on this map, and it has no exits. The south one is the north one turned by 180 degrees. svgq.py reach reports both as islands; that is no mistake.",box=[770,690,1278,1092],meant=True),
O('two-halves-south',[D,V],"The south network, as in two-halves.",box=[770,1084,1278,1486],meant=True),
O('near-touch-west',[V],"The round hall and the oval hall nearly touch here, as on the game map. There is no way between them.",box=[800,1064,864,1104]),
O('near-touch-east',[V],"The oval hall and the round hall nearly touch here, as on the game map. There is no way between them.",box=[1184,1072,1248,1112]),
O('dais-ramps',[D,V],"Three things to know of the raised round dais in four of the round halls: it stands about 2 yalms over the floor, so its edge is a ledge; it is open on the side of the ramp, and the two short lines are the ramp's side walls, whose ends are free on purpose. The ramp climbs between those lines, toward the round part; the game map draws ramp and dais as a small square and a circle. This entry's box is the one in H-7; the others are at (830, 1024), (1218, 1152) and (958, 1280).",box=[1058,876,1110,916]),
O('standing-stone-north',[D],"A tall standing stone with a carved door sign on a low rock stands on the floor here. It is no wall, so it is not drawn. It may need a landmark; the game map shows nothing here.",box=[1222,740,1246,762]),
O('standing-stone-south',[D],"The same standing stone as in standing-stone-north.",box=[802,1414,826,1436]),
O('oval-basins',[D,V],"The four oval halls are plain floor at height 0 on floor-L1. The basin 6 to 10 yalms under each has nearly the same outline, so it is not drawn: dashed lines would only double the wall. This box is one of the four.",box=[784,700,880,836]),
O('simplified-walls',[V],"Left out on purpose, as on the game map: the shallow zigzag bays along the corridors, the ribs round the round halls (about 2.5 yalms deep, 3 wide) and the blind niches on the short ends of the oval halls. The blind niches on their long sides are drawn, as the game map draws them. The side chambers keep their true cross shape, where the game map has circles.",box=[770,690,1278,1486]),
]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Cartographer, map 178/4, round r0

No findings or feedback were open.

## Drawn

- Two separate networks of halls and corridors, all laid floor with built walls. The south one is the north one turned by 180 degrees; I checked this on the traced lines.
- Side chambers are floor with walls, open at their doors, because the game map draws them as part of the halls and `rooms.geojson` has no rooms. The brief's warning about floor behind doors covers the whole north network, which people walk through, so it is not in `interiors`.
- The four oval halls are plain floor at height 0, with the outline taken from the rim in the halls trim.
- The raised dais in four round halls has a ledge, open at its ramp.

## Moved or left out on purpose

- All walls are ruled anew; no traced line is kept as it was. The zigzag bays of the corridors, about 1 yalm deep, are ruled straight.
- The ribs round the round halls are left out, as on the game map.
- The first 5 yalms of corridor beside each oval hall's long side are drawn as wide as the rest; in the data they are about 1.3 yalms narrower on each side.
- The blind niches on the short ends of the oval halls and the basins under them are not drawn.

## Unsure

- The ribs are larger than the size W-07 lets go without question. I followed the game map.
- Whether the basins under the oval halls should show in some way. The data says players reach them; I found nothing that says how.
""")
