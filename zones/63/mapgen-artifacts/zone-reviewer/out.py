import json
N=[]
def cell(x,y): return "ABCDEFGHIJKLMNO"[int((x-64)//128)]+"-"+str(int((y-64)//128)+1)
def add(m,role,sev,cat,title,text,box,ids=(),at=None):
    x,y=at or ((box[0]+box[2])/2,(box[1]+box[3])/2)
    N.append(dict(map=f"63/{m}",role=role,cell=cell(x,y),box=box,ids=list(ids),severity=sev,category=cat,title=title,text=text))
def union(b): return [min(q[0] for q in b),min(q[1] for q in b),max(q[2] for q in b),max(q[3] for q in b)]
def spots(b): return "; ".join(f"{cell((q[0]+q[2])/2,(q[1]+q[3])/2)} {q}" for q in b)
SAME=("These are the same lava pools as on the other maps of the zone: a hole in the cave floor with a flat lava surface about 3 yalms down. "
"The zone needs one drawing for them (exits.html, 'Several maps of one zone'). The model is map 63/2 and the bend pools of 63/4: a closed wall line, the floor cut out inside it, and lava in ochre (rm-f-canopy).")
M={3:[[1053,729,1072,747],[1178,862,1193,881],[729,1112,747,1129],[985,1167,1003,1186]],
5:[[724,782,742,802],[1167,981,1185,998],[1112,1053,1130,1072],[1039,1237,1058,1254],[972,1314,988,1326],[995,1317,1008,1330],[993,1347,1014,1367]],
6:[[1053,729,1072,747],[977,1044,996,1062],[842,1193,862,1213],[898,1225,918,1246],[1284,1162,1304,1182],[1256,1168,1266,1180],[1251,1187,1262,1201]],
9:[[917,719,935,739],[669,920,688,939],[656,1045,675,1062],[913,1237,932,1255],[1234,858,1252,874]]}
for m,b in M.items():
    note={3:"",5:" The last one is a ring with a rock in the middle, the two before it flank the way into the chamber.",6:" The third to fifth are rings with a rock in the middle; the last two flank the way into the chamber.",9:""}[m]
    add(m,"cartographer","medium","missing",f"{len(b)} lava pools in the floor are not drawn",
      f"The map shows plain floor where the texture and the height map have a lava pool. {SAME} Draw each pool as one closed rm-s-wall along its rim, simple, and take the floor out inside; no data-pit and no data-hole. A way past each pool must stay open. Places: {spots(b)}.{note} The positions are read off the texture; take the exact rims from it.",union(b),at=((b[0][0]+b[0][2])/2,(b[0][1]+b[0][3])/2))
    add(m,"decorator","medium","missing",f"{len(b)} lava pools have no lava",
      f"Goes with the cartographer's finding on the same pools. {SAME} Fill each with rm-f-canopy on the water layer, up to its wall line, as lava-pit-1 to lava-pit-6 on 63/4; a rock in the middle of a ring stays free, as in lava-pit-4 on 63/2. Places: {spots(b)}.",union(b),at=((b[0][0]+b[0][2])/2,(b[0][1]+b[0][3])/2))
P={6:(["wall-19","wall-20","wall-21","wall-22","wall-23","wall-24","wall-25","wall-26","wall-33"],[657,740,1308,1258],(671,752)),
7:(["wall-t93e1e","wall-t3f3cf"],[986,917,1123,1379],(1114,926)),
8:(["wall-tc3e3a","wall-t4ef87"],[816,1306,1296,1446],(1287,1314)),
9:(["wall-7","wall-8"],[1296,1381,1328,1436],(1311,1392))}
for m,(ids,box,at) in P.items():
    g=" The gorge outlines keep data-pit: they are deep shafts, and all maps draw them brown alike."
    add(m,"cartographer","medium","design","Lava pools are filled brown like the deep gorge",
      f"{', '.join(ids)} carry data-pit, so compose fills them in the dark brown of the gorge. On 63/2, 63/4 and 63/10 such a pool is ochre, so the same pool looks like two different things from map to map. {SAME} Take data-pit off these outlines only and leave the lines and the cut floor as they are.{g}",box,ids,at)
    add(m,"decorator","medium","design","Lava pools need the ochre lava fill",
      f"Goes with the cartographer's finding on {', '.join(ids)}: once data-pit is off, the pools are empty. Fill each with rm-f-canopy on the water layer, up to its wall line, as on 63/4. Nothing goes into the gorge.",box,ids,at)
add(1,"decorator","medium","design","Lava pools are outlines with no lava in them",
 f"The pools read as rocks or marks on the floor: ledge-431, ledge-432, ledge-433, ledge-t39db3 and ledge-t4f631 are empty outlines, and pool.west, pool.hall-1 to pool.hall-4 and pool.south thin empty ones. {SAME} Fill each with rm-f-canopy up to its line. Inside ledge-t39db3 and ledge-t4f631 the rocks rock.pool-s and rock.pool-e stay as they are.",
 [797,976,1142,1382],["ledge-431","ledge-432","ledge-433","ledge-t39db3","ledge-t4f631","pool.west","pool.hall-1","pool.hall-2","pool.hall-3","pool.hall-4","pool.south"],(1050,1000))
add(1,"cartographer","low","design","Six small lava pools have a thin edge instead of a wall line",
 f"pool.west, pool.hall-1 to pool.hall-4 and pool.south are only the decorator's thin edge, while the five larger pools here and the same small ones on 63/2 and 63/4 have a wall line. The drop to the lava is about 3 yalms, so it needs a line (W-05). {SAME} The thin edges then go.",
 [797,976,1135,1382],["pool.west","pool.hall-1","pool.hall-2","pool.hall-3","pool.hall-4","pool.south"],(806,995))
L=[f"lava-{i}" for i in range(1,20)]
add(10,"cartographer","low","design","Lava pools have a thin edge instead of a wall line",
 f"lava-1 to lava-19 have the right ochre, but a thin edge (rm-s-water_edge) with the floor running on under them. On 63/2 and 63/4 the same pools have a wall line. The drop to the lava is 2 to 3 yalms, so it needs one (W-05). {SAME} The decorator's thin edges then go; the fill stays.",[797,798,1191,1251],L,(1000,998))
add(4,"decorator","low","missing","Two rock pillars in the lava hall are not drawn",
 "The texture has a rock pillar in each half of the lava, near (897, 1080) and (966, 1038). In the same kind of hall on 63/2 the four rocks are drawn (wall-15 to wall-18 there), so the two halls look drawn by different hands. Leave the two rocks free in lava-west and lava-east, each with an outline.",[878,1026,980,1100],["lava-west","lava-east"],(897,1080))
D={1:(["floor-2","floor-3","floor-4","floor-5"],[855,983,1408,1385],(864,1290),"63/2 and 63/3",'They have data-covered="yes"; set it to "no".'),
4:(["floor-3","floor-4","floor-6","floor-7","floor-8"],[798,792,1270,1384],(815,800),"63/3, 63/5 and 63/9",'Set data-covered="no" on them, as compose now decides by itself; floor-2 and floor-5 are already solid.'),
9:(["floor-6","floor-7"],[860,855,1216,1257],(1198,864),"63/5 and 63/8",'Set data-covered="no" on them, as compose now decides by itself; the other four passages here are already solid.')}
for m,(ids,box,at,o,h) in D.items():
    add(m,"cartographer","low","design","Passage sides are dashed here and solid on the other map",
     f"The strips {', '.join(ids)} have dashed sides, while the other side of the same doors on {o} has solid ones. Every passage in the zone is the same tunnel through rock, and most are solid. {h}",box,ids,at)
s=("The ten maps fit together: all 23 passages lie where the other map has them and are open on both sides, no floor is on two maps but the strips at the doors, and there are no names to compare. "
"What does not fit is the lava: the same pools are ochre with a wall line, ochre with a thin edge, empty, brown like the gorges, or missing. Some passage sides are dashed on one map and solid on the other.")
json.dump({"format":"remapster-review-delta/1","summary":s,"new":N,"changes":[]},open("out/review-delta.json","w"),indent=1)
open("out/report.md","w").write("""# Zone review r0, Lebros Cavern (63)

"""+s+"""

## What I am unsure of

- **The look of lava.** The style guide only says that lava stays ochre. I took the way of 63/2 and 63/4 as the model: wall line, floor cut out, ochre fill. The brown of a pit (W-12) would also be possible, as on 63/7 and 63/8. An editor may want to settle this before the fixes.
- **The gorges.** They have lava at the bottom too, but 27 yalms and more down. All six maps with a gorge draw it brown, so I left it. The lava halls on 63/2 and 63/4 stay ochre: the game map tints them.
- **The missing pools.** The game map leaves out nearly all the small pools, on every map. I ask for them because six maps (1, 2, 4, 7, 8, 10) already draw theirs, and they are drops of about 3 yalms. Leaving them out on all maps would be just as even.
- **The walkable floor in the pools.** `walkable.geojson` counts a flat sheet at the bottom of the pools as floor. I took it for the lava, not for a way. I did not test it in the game.
- **Positions of the missing pools** are read off the texture, good to a few px.
- **Dashed or solid passage sides.** By E-02 rock over a way means dashes, which could speak for dashes everywhere. I asked for solid, as most strips are.

The passages were compared by their strips and by eye at zoom 2, not each at full size.
""")
print(len(N)); [print(n['map'],n['role'],n['severity'],n['cell'],n['title']) for n in N]
