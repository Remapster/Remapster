import re,json
def walls(i):
    s=open(f"maps/{i}/drawing.svg").read(); W={}
    for t in re.findall(r"<path[^>]*>",s):
        if 'data-layer="walls"' not in t or 'ledge-' in t: continue
        n=[float(x) for x in re.findall(r"-?\d+\.?\d*",re.search(r' d="([^"]*)"',t).group(1))]
        p=list(zip(n[::2],n[1::2])); 
        if t.count('Z"'): p.append(p[0])
        W[re.search(r' id="([^"]*)"',t).group(1)]=p
    return W
def corr(i):
    W=walls(i); S=[]
    for k,p in W.items():
        for a,b in zip(p,p[1:]):
            if a[0]==b[0]: S.append((k,'v',a[0],min(a[1],b[1]),max(a[1],b[1])))
            elif a[1]==b[1]: S.append((k,'h',a[1],min(a[0],b[0]),max(a[0],b[0])))
    ids={}
    for x in S:
        for y in S:
            if x[1]==y[1] and 11.5<=abs(x[2]-y[2])<=14.5 and min(x[4],y[4])-max(x[3],y[3])>=16: ids[x[0]]=1;ids[y[0]]=1
    P=[q for p in W.values() for q in p]
    return list(ids),[int(min(q[0] for q in P)),int(min(q[1] for q in P)),int(max(q[0] for q in P)),int(max(q[1] for q in P))]
def cell(b):
    x=(b[0]+b[2])/2-64;y=(b[1]+b[3])/2-64
    return f"{chr(65+int(x//128))}-{int(y//128)+1}"
N=[]
def add(m,role,box,ids,sev,cat,title,text,c=None):
    N.append(dict(map=f"275/{m}",role=role,cell=c or cell(box),box=box,ids=ids,severity=sev,category=cat,title=title,text=text))
full="The corridors of this zone are all of one kind. Their floor is about 18 px (11.5 yalms) wide in walkable.geojson and in the texturemap, and 275/2, 275/10, 275/11, 275/13 and 275/14 draw it so, as does the game map in its proportions. "
sq=" The round chambers are too small as well: they are drawn about 44 px across with short cut corners, and the floor is a true octagon about 54 px across, its slanted sides running right to the corridor's mouth (see 275/2, H-7 to I-8)."
for m,w,oct in [(1,12,1),(3,12,1),(4,12,1),(5,13,1),(6,12,1),(7,12,1),(8,12,0),(9,14,0),(12,12,0),(15,12,1),(16,12,1)]:
    ids,b=corr(m)
    add(m,"cartographer",b,ids,"medium","correctness","The corridors are narrower than on the other maps",
     full+f"Here they are {w} px wide, so a corridor changes its width where a player goes from one map to the next."+(sq if oct else "")+
     " Right: the corridor walls on the edge of the walkable floor, about 18 px apart"+(", and the chambers as full octagons" if oct else "")+
     ". Only the doorways keep the door's width of about 12 px (7.7 yalms). The box is the whole map, as every corridor is meant.")
end="The corridor to the middle of the zone ends at a wall here. In mg view a door stands at its end ({d}), the same door as at the end of the same corridors on 275/5 (1072, 1180), 275/9 (832, 876) and 275/14 (892, 1000), and those three maps are open there and fade out. A door is an opening (R-07, E-01). Right: the wall open at the end, as wide as the door, and a short way past it in context, as on 275/14. The game map draws the same closed end on all of these maps, so it does not tell them apart."
add(2,"cartographer",[887,1239,905,1332],["wall-t51c2b"],"medium","wrong","The south corridor is closed at its door",end.format(d="_pmg in doors.md, at 896, 1331"))
add(10,"cartographer",[1267,1073,1285,1176],["floor-9"],"medium","wrong","The south corridor of the east hall is closed at its door",end.format(d="_pmh in doors.md, at 1276, 1175")+" The wall to open is the one across the end at y 1173.")
add(13,"cartographer",[1197,887,1299,905],["wall-tbf6e9","wall-t24bc3"],"medium","wrong","The east corridor of the north hall is closed at its door",end.format(d="passages.json has the way on at 1296, 896"))
pit="The lower corner of the great hall lies about 10 yalms below the rest, and the ledge round it has no red arrow. 275/1 (857, 990) and 275/7 (989, 990) have the same hall with the same drop and an arrow across the ledge. One thing, one drawing (Z-01, E-09). Right: one rm-one-way across {l}, from the high floor to the low one."
add(3,"decorator",[1046,790,1126,870],["ledge-t92829"],"medium","missing","The drop in the north-east hall has no one-way arrow",pit.format(l="ledge-t92829, at its east side (1126, 830), pointing west")+" The two side ledges of the west hall (ledge-t6395b, ledge-tbfd51, F-10) are one-way drops as well, like those with arrows in the hall of 275/4; give them small arrows if they fit.")
add(6,"decorator",[1082,1082,1155,1155],["ledge-t651b4"],"medium","missing","The drop in the great hall has no one-way arrow",pit.format(l="ledge-t651b4, at its east side (1155, 1118), pointing west"))
ter="The raised sides of the {h} end in ledges that people can drop down and not climb. 275/4 has the same kind of ledge in its great hall, with a red arrow across each (948, 942 and 948, 1034). Here there is none (Z-01, E-09). Right: one rm-one-way across each ledge, from the raised side to the ramp, small if the full one does not fit."
add(2,"decorator",[813,812,979,884],["ledge-tf5d96","ledge-teda7a"],"low","missing","The ledges of the north hall have no one-way arrows",ter.format(h="north hall"))
add(8,"decorator",[1101,1159,1267,1232],["ledge-t4f4e6","ledge-t528c0"],"low","missing","The ledges of the south hall have no one-way arrows",ter.format(h="south hall")+" The same goes for ledge-tbb82f and ledge-t2e697 in the north-west hall (G-6).")
add(5,"decorator",[1014,854,1090,893],["ledge-t7dd14","ledge-tcd1bc"],"low","missing","The ledges of the large hall have no one-way arrows",ter.format(h="large hall"))
lg=[k for k in re.findall(r'id="(ledge-[^"]*)"',open("maps/9/drawing.svg").read())]
add(9,"decorator",[882,1088,958,1128],lg,"low","missing","The ledges of the long hall have no one-way arrows",ter.format(h="long hall"))
root="A great root breaks through the floor of this chamber (dark spot in the texturemap; plain to see in mg view). {w} The same root is drawn on 275/2 (1089, 897) and 275/8 (865, 1029), so a player takes this chamber for an empty one (Z-01). Right: the root at {p}, drawn as on 275/8 (path roots: paper fill, rm-s-decoration)."
add(1,"decorator",[1234,1078,1254,1098],[],"low","missing","The root in the south-east chamber of the ring is missing",root.format(w="The map shows nothing there.",p="1244, 1088"))
add(4,"decorator",[1046,1175,1066,1195],[],"low","missing","The root in the south ring is missing",root.format(w="The map shows nothing there.",p="1056, 1185"))
add(6,"decorator",[886,1020,906,1040],[],"low","missing","The roots in two chambers are missing",root.format(w="The map shows nothing there.",p="896, 1030")+" Also in: H-6, a second one at 960, 770.")
add(2,"decorator",[1081,889,1097,905],["great-root"],"low","design","The root is drawn in another way than on 275/8","The root in the north-west chamber is a dark dot in a dark ring here. On 275/8 (865, 1029) the same root is a brown outline filled with paper. One landmark has one drawing (Z-01). Right: draw it as on 275/8, about 16 px across, in place of the dot. The ring round it is the cartographer's and has its own finding.")
add(2,"cartographer",[1081,889,1097,905],["wall-1","floor-5"],"low","design","A wall ring stands round the root","wall-1 and the hole in floor-5 go round the root in the north-west chamber. 275/8 has whole floor there, and the root is the decorator's alone. Right: whole floor and no wall-1, so that the root looks the same on both maps (Z-01).")
for m,ids,b,o in [(2,["floor-2","floor-3","floor-7","floor-17","floor-20"],[776,756,1225,1204],"275/1 and 275/3"),(5,["floor-3","floor-7","floor-14","floor-15","floor-21"],[768,656,1154,1251],"275/1 and 275/4"),(8,["floor-2","floor-3","floor-23","floor-25","floor-26"],[794,645,1307,1286],"275/4, 275/6 and 275/9"),(14,["floor-3","floor-6","floor-9"],[688,720,1221,1304],"275/12, 275/13 and 275/15"),(16,["floor-3","floor-11"],[894,802,1090,870],"275/14")]:
    add(m,"cartographer",b,ids,"low","design","Ways past the passages are dashed, on the maps they lead to solid",f"These ways past a passage have dashed sides. Seen from the other side, on {o}, the same passages have solid ones, and so do most maps of the zone. All are the same door with a corridor or hall behind it, so they need one style (Z-01, E-02). Right: data-covered=\"no\" on these context floors, as 275/1, 275/6 and 275/12 have it.")
add(3,"compose",[448,80,1600,280],[],"low","design","Only 275/1 and 275/2 have a map number under the title","275/1 and 275/2 have \"Map #1\" and \"Map #2\" under the title. This map and 275/4 to 275/16 have nothing there, and their exits.json has \"map\": null. Right: the same on all sixteen maps, with a number or without.",c="H-1")
json.dump({"format":"remapster-review-delta/1","summary":"All sixteen maps line up at their passages, no floor is missing or doubled, and there are no names to compare. They do not look drawn by one hand: corridors and round chambers have two sizes, three of six corridors to the middle are closed at a door that is open on the others, and arrows, roots and the ways past passages are drawn on some maps and not on others.","new":N,"changes":[]},open("out/review-delta.json","w"),indent=1)
for n in N: print(n["map"],n["role"],n["cell"],n["severity"],len(n["ids"]),n["box"],n["title"])
