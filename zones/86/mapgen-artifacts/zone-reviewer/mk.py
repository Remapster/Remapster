import json
R='./'
def cell(b):
    x=(b[0]+b[2])/2-64;y=(b[1]+b[3])/2-64
    return f"{chr(65+int(x//128))}-{int(y//128)+1}/{'abcd'[int(x%128//32)]}{int(y%128//32)+1}"
N=[]
def f(m,role,box,ids,sev,cat,title,text):
    N.append(dict(map=f"86/{m}",role=role,cell=cell(box),box=box,ids=ids,severity=sev,category=cat,title=title,text=text))
f(1,"decorator",[1062,1037,1078,1072],["ledge-1"],"medium","missing","The drop at ledge-1 has no red arrow",
 "ledge-1 lies right across the way. The height map falls there from about 0 yalm in the east to about -10 in the west, so people can jump down to the west and not climb back. On 86/10, 86/11, 86/12 and 86/14 every such drop has the red one-way arrow (E-09); here there is none, and the line reads as a wall that closes the way. Right: one rm-one-way across ledge-1 near (1073,1056), the tail on the floor to the east, the head on the floor to the west, clear of the walls.")
f(5,"decorator",[868,864,884,878],["pond-north-west","pond-north-west-edge"],"medium","wrong","A pond lies in the way to 86/4 that no other map has",
 "pond-north-west fills most of the narrow way between the hall and the northern passage to 86/4 (864,896), so the way looks blocked by water. The game map shows no green here; its green spots are pond-west and pond-east only. The brown pool on the floor in the texture is the same one that lies in the ways of 86/2, 86/6, 86/9, 86/10, 86/11, 86/12, 86/14, 86/15, 86/16, 86/17 and 86/18, and none of those maps draws it, nor does their game map. Right (S-01, Z-01): plain floor here, without this pond and its edge. The other two ponds stay.")
steps="Each is the same slope as on 86/5, 86/9, 86/10, 86/14 and 86/15: about 10 yalm down in bands of rock that run across the way in the texture. Those five maps draw the bands as steps (five or six rm-s-stair lines, F-08); here the slope is bare, so one kind of thing has two looks (Z-01). Right: the same thin lines across the climb, along the rock bands. "
f(11,"decorator",[1106,718,1270,890],[],"medium","missing","The six stepped slopes have no steps",
 steps+"They are at about (1122,732), (1255,740), (1105,860) and (1185,880) round the north hall, and at (1108,1245) and (1244,1236) at the south hall. The box is round the first four. Also in: I-10, J-10.")
f(16,"decorator",[984,1160,1010,1186],[],"medium","missing","The stepped slope to the south hall has no steps",
 steps+"It is at about (995,1173), between the crossing and the south hall.")
f(17,"decorator",[982,926,1010,952],[],"medium","missing","The two stepped slopes have no steps",
 steps+"They are at about (996,940), south-west of the north hall, and at about (1180,1002), on the way down its east side. The box is round the first.")
hook="The side of the wall runs out into a small hook with floor in it. It is the mouth of a drain beside the pool in the way: black in the texture, outside the walkable floor, and not on the game map. The same mouths are on 86/2, 86/5, 86/9, 86/11, 86/12, 86/14, 86/15, 86/17 and 86/18, and there the wall goes straight past them. Right (W-07, Z-01): the wall and floor-1 pass the mouth as on the game map. "
f(6,"cartographer",[988,986,1012,1000],["wall-tb4042","wall-t66fe9","floor-1"],"low","wrong","A drain's mouth is drawn as a dead end",hook+"Here it is at about (1000,992).")
f(16,"cartographer",[908,1048,934,1062],["wall-t87797","wall-t56eee","floor-1"],"low","wrong","Two drain mouths are drawn as dead ends",hook+"Here there are two, at about (918,1056) and (1057,1046). Also in: H-8.")
pale="People cannot walk into the flooded cave behind the pool, so its lines step back to half opacity (F-03). 86/14 does this with data-unreached=\"1\" on the cave's wall; 86/10 and 86/11 have a pale edge there too. "
f(5,"cartographer",[896,1025,954,1085],["wall-t6a56a"],"low","design","The flooded cave has full wall lines, not pale ones",
 pale+"Here the line round the cave of pond-west has its full strength. Right: split wall-t6a56a where the floor's edge meets the pond and mark only the part round the cave as unreached. The small nook of pond-east keeps its full wall, as on 86/14.")
f(15,"cartographer",[1220,832,1281,894],["wall-1","wall-2"],"low","design","The two flooded caves have full wall lines, not pale ones",
 pale+"Here the lines round pond-northeast (wall-1) and pond-south (wall-2, at about (1056,1125)) have their full strength. Right: mark the parts round the two caves as unreached. The small nook of pond-northwest keeps its full wall. Also in: H-9.")
f(16,"cartographer",[1024,1296,1088,1344],["wall-1"],"low","design","The flooded cave has full wall lines, not pale ones",
 pale+"Here the line round the cave of water.lake-south has its full strength. Right: mark the part of wall-1 round the cave as unreached. The nook of water.lake-north keeps its full wall.")
f(16,"decorator",[1046,1303,1067,1322],["lake-pillar"],"low","wrong","A pillar in the flooded cave that the other maps leave out",
 "lake-pillar is one of three rock pillars in this cave in the texture. The same pillars stand in the flooded caves of 86/5, 86/10, 86/11, 86/14 and 86/15, which draw plain water, and the game map shows only green. Right (Z-01): plain water without lake-pillar.")
f(17,"decorator",[964,842,1022,892],["water.basin-north-west","water.basin-north-west-shore"],"low","design","The flooded cave has a hole in its water and a fainter edge than the others",
 "water.basin-north-west leaves an oval of bare paper at about (1007,866) that reads as an island. The game map shows plain green there, and the caves of 86/5, 86/10, 86/11, 86/14 and 86/15 are plain water. Its shore is also fainter than on any other map: rm-s-water_edge is pale already, and data-unreached halves it again. Right (Z-01): water without the oval, and a shore as strong as on 86/10 and 86/11, without data-unreached. The same goes for the shore of the pond in the north-east, water.pond-north-east-shore.")
arr="The arrow has 65 % of its size, while those on 86/11 and 86/12 are whole. L-06 allows the small one only where the head is wider than the way. The way here is over 30 px wide and the whole head about 21, and 86/11 has whole arrows in ways as narrow. Right (Z-01): the whole rm-one-way, 112 by 40, at the same spot on the edge. "
f(10,"decorator",[1008,1104,1083,1131],["drop-ledge-1"],"low","design","The red arrow is smaller than on 86/11 and 86/12",arr)
json.dump(dict(format="remapster-review-delta/1",
 summary="The eighteen maps fit together: all 42 passages are open on both sides and lie at the same place, no floor is on two maps, and walls and ground look like one hand. What differs is how things that repeat are drawn: a drop without its arrow on 86/1, a pond in the way on 86/5, and stepped slopes left bare on 86/11, 86/16 and 86/17. The rest are small differences in the flooded caves, the drains and the size of one red arrow.",
 new=N,changes=[]),open(R+'out/review-delta.json','w'),indent=1,ensure_ascii=False)
for n in N: print(n['map'],n['role'],n['cell'],n['severity'],n['title'])
