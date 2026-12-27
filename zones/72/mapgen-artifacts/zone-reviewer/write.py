import json
new=[]
def cell(b):
    x=(b[0]+b[2])//2; y=(b[1]+b[3])//2
    c=(x-64)//128; r=(y-64)//128
    return f"{chr(65+c)}-{r+1}/{'abcd'[(x-64)%128//32]}{(y-64)%128//32+1}"
def add(m,role,box,ids,sev,cat,title,text):
    new.append(dict(map=f"72/{m}",role=role,cell=cell(box),box=box,ids=ids,severity=sev,category=cat,title=title,text=text))

for m,n,others in ((1,"Zhayolm Remnants",""),(4,"Silver Sea Remnants","")):
    add(m,"decorator",[830,340,1220,430],[],"medium","missing",f"The name {n} is missing",
     f"The game map prints ~{n}~ under the title, at about (1024, 384). This map has no such label, while 72/2, 72/3 and 72/5 have theirs (Arrapago Remnants, Bhaflau Remnants, Nyzul Isle) at the same place. Without it a player cannot tell which of the look-alike maps this is (Z-01, N-03). Right: the label \"{n}\", type place, centred at (1024, 384), without the flourishes, as on 72/2.")

pond={2:([970,911,1078,962],["basin-north-water","basin-west-water","basin-east-water"]),
3:([970,1086,1078,1136],["basin.west.water","basin.east.water","basin.balcony.water"]),
6:([943,970,994,1036],["basin-round-water","basin-north-water"]),
7:([943,1012,994,1078],["basin-terrace-water","basin-south-water"])}
for m,(b,ids) in pond.items():
    add(m,"decorator",b,ids,"medium","wrong","The discs of the platforms are filled as ponds",
     "The turquoise disc is the top of a low platform that people step on: the walkable floor runs across it, and the game map shows no water here (S-01). The same platforms are drawn without water on 72/1, 72/4, 72/5, 72/8, 72/9, 72/10, 72/11 and 72/12, so one thing reads as a pond here and as a platform there (Z-01). Right: these circles as plain rm-s-decoration rings without the pond fill, as on 72/1 (platform-west-disc). Keep their place and size.")

arrow={1:([961,1090,1087,1178],["ledge-taf043"],"the south side of the hall","down"),
2:([961,871,1087,958],["ledge-t9e50b"],"the north side of the hall","up"),
3:([961,1090,1087,1178],[],"the south side of the hall","down"),
4:([961,870,1087,958],["ledge-ted8fb"],"the north side of the hall","up"),
5:([1310,1024,1404,1152],["ledge-119","ledge-121","ledge-120"],"the end of each of the three halls (north, east and south)","out of the hall, one arrow in each"),
7:([902,960,990,1088],["ledge-t2edbc"],"the west side of the hall","left"),
8:([1060,960,1147,1088],["ledge-t30bee"],"the east side of the hall","right"),
11:([961,902,1087,990],["ledge-t87428"],"the north side of the hall","up"),
12:([833,866,959,954],["ledge-te06c7","ledge-taf7a6"],"the end of both halls (south of the north-west one, west of the south-east one)","out of the hall, one arrow in each")}
for m,(b,ids,where,d) in arrow.items():
    also=" Also in: H-6, H-11." if m==5 else (" Also in: I-9." if m==12 else "")
    add(m,"decorator",b,ids,"medium","missing","No one-way arrow at the drop into the low court",
     f"At {where} the floor drops about 4.5 yalms to the low court in front of the arches. Only a low kerb stands on the edge, and the court has no stairs or ramp back up, so by the data it works one way (E-09). 72/6, 72/9 and 72/10 have a red arrow at the very same drop; here there is none, so the same place reads as harmless (Z-01). Right: the stencil rm-one-way across the ledge beside the half-round balcony, pointing {d}, in its own size, with its tail on the hall and its head on the court, clear of the platforms.{also}")

add(10,"decorator",[1034,1064,1080,1114],["one-way-hall"],"low","design","The one-way arrow is half as large as on the other maps",
 "one-way-hall is 56 by 20 px; on 72/6 and 72/9 the same arrow at the same drop has the stencil's own size, 112 by 40 px (L-06: a stencil stands in its own size; Z-01). Right: its own size, across the ledge as on 72/9, whose hall has the same shape, clear of the platforms and the column.")

ref="On most maps of the zone (72/1, 72/7, 72/8, 72/9, 72/10, 72/12) the same platform is a plain square with a paper fill and a thin brown rm-s-decoration outline (Z-01: one drawing for one kind of thing). "
def plat(m,b,ids,t): add(m,"decorator",b,ids,"low","design","The platforms are drawn otherwise than on the other maps",ref+t)
plat(2,[970,911,1078,962],["basin-north","basin-west","basin-east"],"Here the outline is the dark rm-s-building, as heavy as a wall. Right: rm-s-decoration.")
plat(3,[970,1086,1078,1136],["basin.west.base","basin.east.base","basin.balcony.base"],"Here the outline is the dark rm-s-building, as heavy as a wall. Right: rm-s-decoration.")
plat(4,[970,911,1078,962],["teleporter-west","teleporter-east","teleporter-middle"],"Here the outline is the dark rm-s-building, as heavy as a wall. Right: rm-s-decoration.")
plat(5,[820,1012,1360,1164],["platform-west","platform-nw","platform-sw","platform-ne","platform-se","platform-east"],"Here the squares have no fill, so the floor shows through. Right: rm-f-paper on them.")
plat(6,[943,970,994,1036],["basin-round-base","basin-north-base"],"Here the corners are cut off. Right: a plain square.")
plat(11,[970,943,1036,994],["platform-teleporter","platform-balcony"],"Here the corners are cut off and there is no fill. Right: a plain square with rm-f-paper.")

add(4,"decorator",[995,961,1053,1023],[f"column-{i}" for i in range(1,13)],"low","design","Dots in the column bases that the other maps do not have",
 "The four three-cornered bases carry three dark dots each. The same bases on 72/3 and 72/5 have the same three columns in the texture and are drawn empty (Z-01: one level of detail). Right: the bases columns-nw, columns-ne, columns-sw and columns-se as they are, without these twelve dots.")

for m,b,ids,w in ((2,[1012,1108,1036,1132],[f"stair-south-{i}" for i in range(1,7)],"x 1014 to 1034"),
 (3,[1012,916,1036,940],[f"stairs.north.{i}" for i in range(1,6)],"x 1014 to 1034"),
 (11,[1012,1076,1036,1100],[f"stair-corridor-{i}" for i in range(1,6)],"x 1014 to 1034")):
    add(m,"decorator",b,ids,"low","design","The stair lines stop short of the walls",
     f"The lines are 12 px long in a corridor of 24 px. The height map climbs across the whole width, and the same flight goes from side to side on 72/1, 72/4, 72/5, 72/6, 72/7, 72/8, 72/9, 72/10 and 72/12 (F-08, Z-01). Right: each line from wall to wall, {w}.")

posts={1:[(996,1126),(1052,1126)],2:[(996,922),(1052,922)],3:[(996,1126),(1052,1126)],4:[(996,922),(1052,922)],
5:[(1350,1060),(1350,1116)],6:[(954,996),(954,1052)],7:[(954,996),(954,1052)],9:[(996,1094),(1052,1094)],
12:[(868,902),(924,902),(1146,1124),(1146,1180)]}
for m,p in posts.items():
    q=p[:2]; b=[min(x for x,_ in q)-5,min(y for _,y in q)-5,max(x for x,_ in q)+5,max(y for _,y in q)+5]
    ex=" The north and south halls have such a pair on each side of their balcony too, at x 935 and 985, y about 762 and 1415: treat them alike. Also in: H-6, H-11." if m==5 else (" Also in: I-9." if m==12 else "")
    add(m,"cartographer",b,[],"low","missing","The columns in the low court are missing",
     "Beside the balcony stand thick round columns that people walk round, about 11.7 square yalms each in the traced walls, so above the 9 that may be left out (W-08). 72/8, 72/10 and 72/11 draw them at the same drop; here they are missing (Z-01). Right: a small closed rm-s-wall_built outline, as wall-t854ff on 72/10, at "+", ".join(f"({x}, {y})" for x,y in p)+"."+ex)

add(2,"cartographer",[826,978,1038,1190],["wall-t9e50b","wall-t3e85d","wall-tc94d1","wall-td87b6","wall-t7efe8","wall-t2d97a","wall-t7d070"],"low","design","The doorways are drawn as necks, on the other maps as a gap in one wall",
 "Each doorway here has two walls 5 px apart with a neck between them. On the other eleven maps the same doorway is one wall line with a gap (for instance wall-1 and wall-2 on 72/10), and 72/3, whose rooms are the same turned over, looks plainly different beside this map (Z-01). Right: one line with the gap at each doorway. Keep every opening where it is and as wide as it is. Also in: F-9, G-9, H-9.")
add(12,"cartographer",[862,690,866,718],["wall-t114d2","wall-tf6eab"],"low","missing","The doorways at both exits are missing",
 "The texture shows a narrow doorway at each exit, at (864, 704) and at (1344, 1120), like those inside the corridors. 72/6, 72/7, 72/8, 72/9, 72/10 and 72/11 draw it at the same spot of their exits; here the corridor runs out at its full width (R-06 on the dungeon page, Z-01). Right: two short jambs at each, x 864 from y 692 to 699 and from 709 to 716, and y 1120 from x 1332 to 1339 and from 1349 to 1356. Keep the way open. Also in: K-9 (wall-t75481, wall-tcae56).")
json.dump({"format":"remapster-review-delta/1","summary":"The twelve maps do not touch: no passage leads from one to another, no floor is on two maps, and the exits are open with one spelling. The halls are alike in the game but not in the drawing: two maps lack their name, four show the platforms as ponds, and only three of twelve mark the one-way drop. The rest is smaller differences in platforms, columns, stairs and doorways.","new":new,"changes":[]},open('out/review-delta.json','w'),indent=1,ensure_ascii=False)
import re
for f in new:
    m=f['map'].split('/')[1]; s=open(f'maps/{m}/drawing.svg').read()+open(f'maps/{m}/decor.svg').read()
    miss=[i for i in f['ids'] if f'id="{i}"' not in s]
    print(f['map'],f['role'],f['cell'],f['box'],f['severity'],f['title'],'MISSING '+str(miss) if miss else '')
