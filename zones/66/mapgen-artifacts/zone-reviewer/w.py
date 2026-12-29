import json
N=[]
def cell(x,y):
    a,b=x-64,y-64
    return f"{'ABCDEFGHIJKLMNO'[a//128]}-{b//128+1}/{'abcd'[a%128//32]}{b%128//32+1}"
def f(m,role,box,ids,sev,cat,title,text,at=None):
    x,y=at or ((box[0]+box[2])//2,(box[1]+box[3])//2)
    N.append(dict(map=f"66/{m}",role=role,cell=cell(x,y),box=box,ids=ids,severity=sev,category=cat,title=title,text=text))
def pts(l): return ", ".join(f"({x}, {y})" for x,y in l)
def bb(l,p=12): return [min(x for x,_ in l)-p,min(y for _,y in l)-p,max(x for x,_ in l)+p,max(y for _,y in l)+p]

# water drawn as a pit
b7=[996,1124,1116,1244]; b2=[1224,1032,1262,1062]
f(7,"cartographer",b7,["wall-14"],"medium","wrong","wall-14 marks a pool as a pit",
 "wall-14 has data-pit, so the pool in the south court is filled brown as an empty shaft. It is the same dark water as the three pools of 66/5 (north, east and south pool), with leaves floating on it, and has their shape; 66/5 and its game map show those green. In 3D the two look alike (66/7 from 1055,1184 to the east, 66/5 from 992,800 to the north-west). Take data-pit off, and leave the pool's outline to the decorator as an inner pond edge, as on 66/5 (W-12, Z-01).")
f(7,"decorator",b7,[],"medium","missing","The pool in the south court has no water",
 "The game shows still water here, as in the pools of 66/5, but the map shows a brown pit. Draw it as on 66/5: one rm-f-pond shape on water with an rm-s-water_edge line round it, along the outline that wall-14 has now. The game map here shows only the outline, without green; the same goes for the ponds of 66/3 and 66/9, which are drawn as ponds. The cartographer takes the pit mark off in a finding of its own.")
f(2,"cartographer",b2,["wall-6"],"medium","wrong","wall-6 marks a pond as a pit",
 "wall-6 has data-pit, so the pond at the end of the cave is filled brown as an empty shaft. It is the same dark water in the same kind of cave as the ponds of 66/3 at (1190, 918) and 66/9 at (1130, 668), which are green. In 3D the three look alike. Take data-pit off. The rock wall behind the pond stays a wall; its near side, where the floor meets the water, is a pond edge and no pit line (W-12, Z-01).")
f(2,"decorator",b2,[],"medium","missing","The pond at the end of the cave has no water",
 "The game shows still water here, as at 66/3 (1190, 918) and 66/9 (1130, 668), but the map shows a brown pit. Draw it as on 66/3: an rm-f-pond shape on water, with an rm-s-water_edge line where the floor meets it. The cartographer takes the pit mark off wall-6 in a finding of its own.")

# red arrow
f(2,"decorator",[776,1008,812,1074],["drop-south"],"medium","wrong","The red arrow stands beside a ramp people walk both ways",
 "drop-south says that the way from the south ledge down to the cavern floor works one way only. Right beside it, in the gap between the two ledge lines at about (806, 1048), the ground slopes evenly from the ledge to the floor, and the walkable floor runs through without a break. The west ledge of this cavern has the same ramp at (748, 996) and no arrow, and neither has any such ledge on the other maps, e.g. 66/6 at (866, 1110). Take the arrow out. The arrows of 66/8 and 66/10 stand at real drops across a tunnel and stay.")

# bridges
B={
1:[(755,923),(784,921),(729,943),(805,947),(729,1040),(805,1037),(755,1061),(784,1063),(879,1049),(973,1051),(859,1075),(999,1071),(857,1104),(883,1125),(1105,1113),(1125,1139),(921,1168),(1127,1168),(947,1189),(1101,1189),(1199,985),(1229,987),(1179,1010),(1255,1007),(1179,1101),(1255,1104),(1199,1127),(1229,1125)],
3:[(943,793),(1104,793),(923,819),(1125,819),(815,857),(819,933),(923,973),(1127,976),(943,999),(1101,997),(987,1037),(1063,1040),(1007,1063),(1037,1061),(883,1115),(976,1113),(857,1136),(997,1139),(859,1165),(999,1168),(880,1191),(973,1189)],
6:[(947,859),(1041,857),(921,879),(1061,882),(923,909),(1063,912),(943,935),(1037,933),(1139,923),(1168,921),(1113,943),(1189,946),(1074,987),(1049,1007),(1051,1037),(1189,1037),(1071,1063),(1168,1063),(819,1051),(909,1051),(793,1071),(935,1071),(795,1101),(933,1101),(815,1127),(912,1127)],
8:[(848,953),(877,955),(827,979),(903,975),(825,1072),(903,1072),(851,1093),(877,1093),(976,953),(1069,955),(955,979),(1095,975),(953,1072),(1093,1069),(979,1093),(1072,1095),(1171,955),(1201,953),(1145,975),(1221,979),(1145,1072),(1223,1072),(1171,1093),(1197,1093),(976,1145),(1072,1145),(955,1171),(1093,1171),(953,1200),(1095,1200),(979,1221),(1069,1221)],
10:[(880,794),(909,795),(859,819),(935,815),(859,909),(935,912),(880,935),(909,933),(1011,795),(1040,793),(985,815),(1061,819),(1101,859),(1127,879),(985,912),(1125,909),(1011,933),(1104,935),(819,987),(912,985),(793,1007),(933,1010),(795,1037),(935,1040),(815,1063),(909,1061),(1007,985),(1104,985),(987,1010),(1125,1010),(985,1040),(1011,1061),(1165,1051),(1191,1071),(1049,1104),(1189,1101),(1168,1127)]}
for m,l in B.items():
    f(m,"cartographer",bb(l),[],"medium","missing","The small wooden bridges at the corners of the halls are missing",
     f"From each raised corner of a hall a short wooden bridge, about 13 px long and 5 px wide, leads over a gully to the ledge along the wall. 66/4, 66/7 and 66/9 draw them; here the ledge runs on as plain ground, as if there were no gully. Seen in the texture map, {len(l)} of them, at about "+pts(l)+". Draw each as on 66/4: a small rm-f-floor_built floor across the ledge, and the gully's two sides under it on walls-hidden, which compose makes short and faint (F-07, Z-01).",at=l[0])
f(2,"cartographer",[716,908,884,1076],[f"wall-{i}" for i in range(7,27)],"medium","readability","The small wooden bridges have their gully lines but no floor",
 "wall-7 to wall-26 are the gully's sides under the ten short wooden bridges at the corners of the cavern. The bridges themselves are missing, so the faint lines read as stray marks or stairs on plain ground. Add an rm-f-floor_built floor over each pair, across the ledge, as on 66/4 and 66/9; the lines stay as they are (F-07, Z-01).",at=(754,921))
f(5,"cartographer",[910,712,1210,1070],[f"floor-{i}" for i in range(2,30)],"low","missing","The gully under the small wooden bridges is not shown",
 "floor-2 to floor-29 are the short wooden bridges at the corners of the pools, light patches without anything under them. On 66/4, 66/7 and 66/9 the gully's two sides run on under each as two short faint lines, which make it read as a bridge. Add those lines on walls-hidden; the height map shows the gully beside each bridge, e.g. at (944, 725) (F-07, Z-01).",at=(946,729))

# passages
P={1:([918,858,1318,898],["floor-3","floor-4"],"both ways out, to 66/3 and 66/4",(928,880)),
2:([858,860,1380,936],["floor-2","floor-3","floor-4"],"all three ways out, to 66/4 (two) and 66/5",(864,880)),
3:([728,728,1254,1254],["floor-1","floor-7","floor-8","floor-13"],"all four ways out, to 66/1, 66/4, 66/6 and 66/8",(1230,736)),
4:([858,732,1316,1256],["floor-2","floor-3","floor-4","floor-5","floor-6"],"five of the six ways out; only floor-1, to 66/1, is dashed",(864,816)),
5:([792,792,1024,1256],["floor-30","floor-31","floor-32"],"all three ways out, to 66/2, 66/4 and 66/6",(812,800)),
8:([824,700,1288,1288],["floor-2","floor-3","floor-4","floor-5","floor-6","floor-7"],"all six ways out, to 66/3, 66/7 and 66/9",(832,845)),
10:([726,854,1024,1320],["floor-25","floor-59","floor-73"],"all three ways out, to 66/6 and 66/9",(745,1056))}
for m,(b,i,t,a) in P.items():
    f(m,"cartographer",b,i,"low","design","The ways past the passages have solid sides, other maps have them dashed",
     f"Solid here: {t}. 66/6, 66/7 and 66/9 draw the same kind of way dashed, so one tunnel changes its look from map to map. Each passage of this zone is a tunnel through rock with a door in it, and rock over the way means dashed sides (E-02, Z-01). "+("Set data-covered=\"yes\" in place of \"no\" on these floors." if m in(3,8,10) else "Set data-covered=\"yes\" on these floors."),at=a)

# hut
f(3,"decorator",[850,823,880,853],["hut","hut-roof"],"low","design","The hut is drawn in another way than the same hut on 66/7",
 "hut and hut-roof are two circles, one inside the other. On 66/7 the same building, a hut on an eight-sided wooden deck, is hut-west, an outline with corners. In 3D from above the deck has eight sides, and nothing on it is round. Draw the deck with eight sides, as on 66/7, and leave out the small circle or make it the hut's own six-sided outline (Z-01).")

# cages
f(10,"decorator",[1300,1184,1322,1206],[],"low","missing","The barred jar in the east cave is not drawn",
 "In this cave stands a large clay jar with a barred door (_juq at 1311, 1193). 66/2 (cage-north, cage-south-west, cage-south-east), 66/7 (barred-jar) and 66/8 (jar-cell) draw the same jar as a small circle. Draw it here too, at about (1310, 1197), with rm-f-paper and rm-s-decoration, r 4, as on 66/2 and 66/7 (Z-01).")
f(8,"decorator",[1150,812,1162,824],["jar-cell"],"low","design","The barred jar has a heavier line than on the other maps",
 "jar-cell is the same barred clay jar as cage-north on 66/2 and barred-jar on 66/7, but has rm-s-building where they have rm-s-decoration, so it looks like another thing. Give it rm-s-decoration, r 4 (Z-01).")
f(8,"decorator",[1284,1149,1294,1159],["clay-jar"],"low","design","A clay oven that no other map draws, and it looks like a barred jar",
 "clay-jar is a clay oven on legs. The same oven stands in caves of 66/1 at (1109, 996), 66/2 at (1042, 1062) and 66/3 at (1058, 1115), where it is not drawn, and the game map shows none. Here its circle looks like the barred jars, which are another thing. Take it out (Z-01).")

# trees
T={1:[(772,960),(902,1091),(1013,1154),(1089,1143),(1201,1061),(1222,1018)],
2:[(764,1014),(826,1024)],3:[(881,1156),(968,959),(1029,1016),(1040,826),(1090,956)],
4:[(978,1040),(1006,937),(1087,895)],6:[(905,1090),(1004,895),(1152,1038),(1170,972)],
7:[(898,1099),(952,913),(964,1087),(1026,828),(1102,1000)],
8:[(868,1051),(978,996),(1016,1064),(1022,1182),(1057,990),(1166,996),(1182,1054)],
10:[(859,1014),(1026,859),(1048,1032),(1086,894),(1093,1077),(1154,1095)]}
for m,l in T.items():
    f(m,"decorator",bb(l,20),[],"low","design","The big trees of the halls are drawn on 66/9 only",
     "66/9 has a conifer at each of the big trunks that stand on the floor of its yards (tree-1 to tree-6). The same trees stand here and are not drawn, so the two maps look like different places. Trees that grow in the dungeon itself are drawn (L-09, Z-01). The height map shows trunks as small rings at about "+pts(l)+". Check each in 3D and draw it as on 66/9, clear of the lines round it.",at=l[0])

json.dump({"format":"remapster-review-delta/1",
"summary":"The ten maps fit together: all 21 passages lie where both maps say, are open on both sides, and no floor is missing or drawn twice. What does not fit is one thing drawn in several ways: still water is a pit on 66/2 and 66/7 and a pond on 66/3, 66/5 and 66/9; the small wooden bridges at the corners of the halls are whole only on 66/4, 66/7 and 66/9; and 66/2 has a red arrow beside an ordinary ramp. Tunnel sides, trees, the hut and the jars differ in smaller ways.",
"new":N,"changes":[]},open("out/review-delta.json","w"),indent=1)
from collections import Counter
print(len(N),Counter((n["map"],n["severity"]) for n in N))
