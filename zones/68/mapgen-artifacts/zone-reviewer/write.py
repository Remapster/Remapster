import json
N=[]
def cell(b):
  x=(b[0]+b[2])/2;y=(b[1]+b[3])/2;return 'ABCDEFGHIJKLMNO'[int((x-64)//128)]+'-'+str(int((y-64)//128)+1)
def add(m,role,box,ids,sev,cat,title,text): N.append(dict(map=f'68/{m}',role=role,cell=cell(box),box=box,ids=ids,severity=sev,category=cat,title=title,text=text))
add(1,'cartographer',[912,1043,928,1061],['floor-1'],'high','missing','Three drops between the halls have no ledge',
 'Between each small hall and the next hall lies a sill of 1.5 to 2 yalms that people can only jump down. It is the same sill as at 68/2 (1435, 987) and 68/3 (1050, 742), which both have a ledge and a red arrow there. Here the way looks open in both directions. Heights: NW hall -3.0, great hall -1.2; north hall 24.9, small east hall 26.8; small east hall 24.9, east hall 26.8. walls.svg has all three as short lines. Right: a ledge (W-05) from wall to wall at each: (917,1058) (919,1051) (922,1049) to the corner near (925,1045); (1109,994) (1111,987) (1114,985) to the corner near (1117,981); (1173,1058) (1175,1051) (1178,1049) to the corner near (1181,1045). Also in: I-8 (two).')
add(1,'decorator',[900,1035,940,1072],[],'medium','missing','The three one-way drops need red arrows',
 'Goes with the finding on the three missing ledges. Each drop works one way, so each needs the stencil rm-one-way (E-09), as on 68/2 and 68/3. Its anchor lies on the new ledge and it points from the higher floor to the lower, here to the north-west at all three: near (920,1052) from the great hall into the NW hall; near (1112,988) from the small east hall into the north hall; near (1176,1052) from the east hall into the small east hall. Also in: I-8 (two).')
add(7,'cartographer',[1436,756,1454,768],['floor-1'],'high','missing','The drop into the round north-east hall has no ledge',
 'Between the large hall and the round hall lies a sill of about 1.9 yalms (-33.1 above, -35.0 below), the same sill as at 68/2 (1435, 987) and 68/3 (1050, 742), which both have a ledge and a red arrow. Here the way looks open in both directions, and it is the way to 68/6. Right: a ledge (W-05) from the west wall near (1437,759) by (1445,760) and (1449,763) to the south corner near (1452,766).')
add(7,'decorator',[1425,745,1465,782],[],'medium','missing','The one-way drop into the round hall needs a red arrow',
 'Goes with the finding on the missing ledge there. People can jump down from the large hall into the round hall and not come back, so the stencil rm-one-way (E-09) belongs on it, as on 68/2 and 68/3: anchor on the new ledge near (1446,761), pointing north-east, from the large hall into the round one.')
P={1:[(951,1090),(1021,1082),(1079,1073),(1109,1117),(1025,1147),(1086,1147)],2:[(1202,1087),(1217,1127),(1287,1138),(1270,1152),(1213,1169),(1327,893),(1381,869),(1430,931),(1400,954),(1422,971)],4:[(1010,1016),(1081,1005),(1101,1025),(1025,1063),(1038,1097)]}
where={1:'the great hall',2:'the south-east hall (the first five) and the north-east hall (the other five)',4:'the hall'}
for m,p in P.items():
  xs=[a for a,_ in p];ys=[b for _,b in p];box=[min(xs)-6,min(ys)-6,max(xs)+6,max(ys)+6]
  cs=sorted({cell([x,y,x,y]) for x,y in p}-{cell(box)})
  add(m,'cartographer',box,['floor-1'],'medium','missing',f'The {len(p)} large pillars are not drawn',
   f'In {where[m]} stand {len(p)} round stone pillars, 8 to 10 px wide, from floor to roof (mg view shows them; the height map has a ring at each). They are the same pillars that 68/3, 68/5 and 68/7 draw as small closed outlines, so the halls look like two kinds of place (Z-01), and with about 20 square yalms or more each they are over the limit of W-08. Right: a closed rm-s-wall outline of about 8 to 10 px, with the floor taken out, as on 68/7, at '+', '.join(f'({x},{y})' for x,y in p)+'. The thin posts of about 4 px stay out. Also in: '+', '.join(cs)+'.')
M={1:('the bank at the south-west corner of the great hall',[972,1095,1012,1135]),2:('the banks at the inner corners of the south-east hall, round (1250,1115), and of the north-east hall, round (1376,930)',[1222,1090,1275,1142]),3:('the two banks beside the shrine in the great chamber, round (925,1250) and (925,1310)',[908,1230,948,1332]),5:('the bank at the inner corner of the west cavern, round (835,1055)',[815,1034,853,1080]),7:('the two banks at the inner corners of the large hall, round (1310,828) and (1385,838)',[1290,812,1405,858])}
for m,(t,b) in M.items():
  add(m,'cartographer',b,['floor-1'],'low','missing','The raised bank has no line, 68/4 draws the same one',
   f'The halls of this zone have raised banks at their inner corners, with a steep edge of 1.5 to 2 yalms. 68/4 draws that edge as a ledge at (1050,1055); here {t} have none. By W-05 a drop of over 1 yalm that people cannot walk up has a line. Right: one plain line along the outer foot of the bank, as ledge-1 on 68/4. If the climb in the brief shows that people can walk up it, say so in the reply: then the line on 68/4 is the one to go.' if m in(2,3,7) else
   f'The halls of this zone have raised banks at their inner corners, with a steep edge of 1.5 to 2 yalms. 68/4 draws that edge as a ledge at (1050,1055); here {t} has none. By W-05 a drop of over 1 yalm that people cannot walk up has a line. Right: one plain line along the outer foot of the bank, as ledge-1 on 68/4. If the climb in the brief shows that people can walk up it, say so in the reply: then the line on 68/4 is the one to go.')
for m,i,b,o in ((1,'wall-1',[712,1045,748,1061],'68/2 and 68/6'),(3,'ledge-t504f0',[1051,1287,1067,1325],'68/2 and 68/6')):
  add(m,'cartographer',b,[i],'low','design','The pond has a full wall line toward the floor',
   f'{i} runs between the floor and the pond as rm-s-wall, as strong as the cave wall, so the pond looks walled off. The same ponds on {o} have the thin edge there, rm-s-water_edge, as S-04 asks for ponds inside the floor. Right: the same line in the class rm-s-water_edge; the cave wall behind the pond stays.')
add(3,'cartographer',[945,1210,989,1354],['wall-3','wall-4','wall-5','wall-6','wall-7'],'low','design','The pillars look heavier than on the other maps',
 'The five pillars are drawn as rm-s-wall_built, sharp octagons with a thick line that nearly fills them. The same pillars on 68/5 and 68/7 are rm-s-wall: rounder, with a thin line and an open middle (W-01, closed outlines up to 16 px; Z-01). Right: the same outlines as rm-s-wall. Also in: G-10, H-11.')
add(6,'decorator',[960,946,1024,972],['oneway.fork'],'low','design','The red arrow is half the size of those on the other maps',
 'oneway.fork is 56 by 20 px. The stencil is 112 by 40 px and has that size at the same kind of drop on 68/2 and 68/3 (L-06: a stencil has its own size; Z-01). Right: width 112 and height 40, with the anchor (44, 21) still on ledge-1 near (989,959).')
s='The seven maps fit together: all eleven passages are open on both maps, in the same place and of the same width, names are spelled alike and no floor is missing or drawn twice. But the same things are drawn on some maps and left out on others: the one-way sill between two halls (missing on 68/1 and 68/7), the large pillars (missing on 68/1, 68/2 and 68/4) and the raised banks (only on 68/4).'
json.dump({"format":"remapster-review-delta/1","summary":s,"new":N,"changes":[]},open('out/review-delta.json','w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write('''# Zone review r0, zone 68

'''+s+'''

## What I am unsure of

- **Sills**: that nobody can walk up them is read from the heights (1.5 to 2 yalms, about 60 degrees) and from the same sill on 68/2 and 68/3, which have a ledge and an arrow. I did not have the climb from the briefs. If people can walk up, the ledges and arrows at 68/2 (1435, 987) and 68/3 (1050, 742) are wrong instead.
- **Raised banks**: their edge is about as steep, but walls.svg has no line for it on any map, while it has one at the three sills of 68/1. So the findings are low, and the line on 68/4 may be the odd one. The five maps should get one answer.
- **Arrows at a passage**: where a one-way drop lies just past a passage, only the map with the drop has the red arrow (68/2, 68/3, 68/6). 68/5 and 68/7 show an open way there. The style guide does not ask for more, so there is no finding.
- **Halvung** on 68/3 is not on the game map; the name comes from the game's data.
- 68/1 has no passage to the other maps. It is reached from Bhaflau Thickets only, and its floor lies apart in the zone, so that is no fault.
- I compared the floor with zone.webp and the walkable floor of each map. Floor that no map has in its data would not show there.
''')
for f in N: print(f['map'],f['role'],f['cell'],f['box'],f['severity'],f['title'])
