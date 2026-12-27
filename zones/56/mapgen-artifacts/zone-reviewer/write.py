import json
N=[]
def cell(b):
    x,y=(b[0]+b[2])/2-64,(b[1]+b[3])/2-64
    return f"{chr(65+int(x//128))}-{int(y//128)+1}/{'abcd'[int(x%128//32)]}{int(y%128//32)+1}"
def add(m,role,box,ids,sev,cat,title,text):
    N.append(dict(map=f'56/{m}',role=role,cell=cell(box),box=box,ids=ids,severity=sev,category=cat,title=title,text=text))
P3=['wall-tb2c06','wall-te8fec','wall-te6e8e','wall-t0cd82','wall-tf5b8f','wall-tbf768','wall-t204a0','wall-t38937']
add(3,'cartographer',[806,935,1240,1050],P3,'medium','wrong','The basins of both halls are marked as pits, but hold water',
 "These eight outlines have data-pit, so compose fills them brown as dry pits (W-12). In 3D the basin at 825,1024 has a water surface at its bottom, like the basins of 56/9, and 56/4 to 56/10 draw the same basins under the same rope bridges as water. W-11: with water in it, it is water. Take data-pit off these eight and keep their lines; the decorator adds the water.")
add(3,'decorator',[806,935,1240,1050],P3,'medium','missing','Water is missing in the basins of both halls',
 "Goes with the finding for the cartographer on the same eight outlines. The four large basins and the four small pools beside the two rope bridges hold water. Draw it as rm-f-pond inside the outlines, as 56/4, 56/5 and 56/9 do (S-03).")
for m,box,ids,t in (
 (6,[874,872,1050,1048],['water-1','water-2','water-3','water-4'],"water-1 to water-4 are enclosed basins and the pools beside the two bridges. Make these four rm-f-pond. water-5 stays rm-f-water: it is the ravine that goes on as water.ravine on 56/7."),
 (8,[872,940,922,1048],['water.pool','water.stream-east','water.stream-west'],"These three are the enclosed basin and the pools beside the bridge. Make them rm-f-pond. water.lake stays rm-f-water, as on 56/10, where the same lake is water.inlet-north."),
 (10,[873,1002,1110,1240],['water.pools','water.sea'],"water.pools, and three parts of water.sea that do not touch the sea: the basin at 873,1194 to 922,1238 and the pools beside the south bridge at 955,1193 to 980,1220 and 940,1214 to 965,1239. Make these rm-f-pond, the three parts as a path of their own. The sea and water.inlet-north stay rm-f-water.")):
    add(m,'decorator',box,ids,'medium','design','The enclosed basins have the colour of rivers and sea, on other maps that of ponds',
     "The same basins under the same rope bridges are the greener rm-f-pond on 56/4, 56/5, 56/7 and 56/9, and rm-f-water here. Ponds have the greener colour (S-03), and one kind of thing has one style on all maps (Z-01). "+t)
arrow="On the upper bank at the bridge's end the floor is at about 15 yalms, and the hall's floor below the ledge at about %s. Nobody climbs back up there, so it is a one-way drop (E-09). 56/3 and 56/9 have the red arrow at the same ledges of the same kind of hall; this map has none. %s Set the stencil rm-one-way across the ledge, tail on the bank, head on the lower floor, clear of water and lines."
for m,box,h,t in (
 (4,[1035,955,1130,1070],'8',"Two banks: north-east at 1113,970 and south-west at 1051,1047."),
 (5,[970,965,1075,1065],'8 to 11',"Two banks: west at 985,981 and east at 1062,1042."),
 (6,[845,910,1070,1070],'5 to 8',"Four banks: 930,925 and 861,983 at the north bridge, 1059,984 and 990,1054 at the south one."),
 (7,[775,1155,870,1262],'5 to 6',"Two banks: north-east at 866,1178 and south-west at 789,1248."),
 (8,[850,975,940,1065],'5 to 7',"Two banks: west at 865,988 and east at 926,1050."),
 (10,[915,960,1140,1258],'5 to 8',"Four banks: 1045,985 and 1124,1052 at the north bridge, 928,1179 and 978,1243 at the south one. At 978,1243 the slope to the south-west is gentler: look whether people can walk back up there, and leave that arrow out if they can.")):
    add(m,'decorator',box,[],'medium','missing','The one-way drops of the halls have no arrow',arrow%(h,t))
add(3,'decorator',[1105,915,1205,950],['drop-east-south'],'low','missing','The north bank of the east hall has no arrow',
 "The other three banks at this map's bridges have a red arrow. The bank at 1188,932 is the same: floor at about 15 yalms, the hall's floor west of it at about 5. Add one rm-one-way across its ledge (E-09), clear of the bridge and the rock at 1150,935.")
add(9,'decorator',[790,1035,890,1130],['drop.west-south-bank','drop.west-east-bank'],'low','missing','Two banks of the west hall have no arrow',
 "The south and east banks have a red arrow. The banks at the north bridge, north-east at 870,1054 and west at 805,1116, lie at about 15 yalms too, over floor at about 6. Add rm-one-way across their ledges (E-09). At 805,1116 the slope is gentler in places: look whether people can walk back up, and leave that arrow out if they can.")
add(9,'cartographer',[811,875,1240,1175],['wall-42','wall-43','wall-44','wall-45','wall-46','wall-47','wall-48','wall-t78abc.1','wall-50','wall-51','wall-52','wall-53','wall-54','wall-t82dbf.1'],'low','design','The basins have a pale edge here and a wall line on the other maps',
 "These lines are rm-s-water_edge. 56/3 to 56/8 and 56/10 draw the rim of the same basins as rm-s-wall. The rim is a drop of about 3 yalms to the water at -1, which takes a ledge line (W-05), so the others are right. Make these fourteen rm-s-wall (Z-01).")
cov="Each of these passages is a tunnel with a door and rock over it, and the map on the other side shows its sides dashed. Here they are solid, so one passage looks open on one map and covered on the other (E-02, Z-01). Put data-covered=\"yes\" on the floor of the way past: "
add(2,'cartographer',[1114,729,1322,1256],['floor-2','floor-26','floor-27','floor-28'],'low','design','Four passages have solid sides, on the other maps dashed ones',cov+"floor-2 (to 56/1), floor-26 and floor-27 (to 56/3) and floor-28 (to 56/5). floor-30 (to 56/6) is dashed already.")
add(6,'cartographer',[858,798,871,832],['floor-16'],'low','design','The north passage has solid sides, on 56/2 dashed ones',cov+"floor-16 (to 56/2).")
add(9,'cartographer',[730,853,1446,998],['floor-2','floor-3','floor-4'],'low','design','All three passages have solid sides, on 56/7 and 56/10 dashed ones',cov+"floor-2 and floor-3 (to 56/7) and floor-4 (to 56/10).")
D={2:['_1kx at 992,1088','_1kz at 1120,1088','_jk1 at 1120,768','_jk3 at 896,1376'],3:['_1ky at 1184,890','_jk0 at 928,1094'],4:['_jk2 at 1056,1094'],7:['_jk7 at 754,1248'],8:['_jk4 at 966,1056'],9:['_jk8 at 762,1120','_jk9 at 864,1222'],10:['_jka at 1018,992','_jkb at 928,1146','_jkc at 992,1286']}
import re
for m,l in D.items():
    pts=[tuple(map(int,re.search(r'(\d+),(\d+)',s).groups())) for s in l]
    x=[p[0] for p in pts];y=[p[1] for p in pts]
    add(m,'cartographer',[min(x)-12,min(y)-12,max(x)+12,max(y)+12],[],'low','correctness','Inner doors are drawn as wide as the tunnel',
     "By doors.md these doors are 5 yalms wide, 8 px, in a tunnel of about 14 px. A doorway in a dungeon has its true width (R-06). 56/6 draws it so, with a short built wall from each side (wall-35 to wall-38); here the tunnel runs through with no doorway. Draw the two short walls at: "+', '.join(l)+'.')
add(10,'cartographer',[938,1003,1093,1222],['wall-15','wall-20','wall-31','wall-32','wall-34'],'low','readability','Dashes lie on both rope bridges, on no other map',
 "The banks of the pools under the bridges are on walls-hidden and show as short dashes on the planks. 56/3 to 56/9 show plain planks. Under a narrow bridge the bank of water is left out (F-07). Take these five lines out.")
add(10,'decorator',[1062,890,1092,962],['water.inlet-north'],'low','missing','The two rocks in the lake are only on 56/8',
 "The lake at the passage to 56/8 is on both maps. 56/8 draws two rocks in it, at its 891,1091 and 883,1140; that is 1083,899 and 1075,948 here, where there is only water. One landmark has one drawing (Z-01): draw both rocks here with the shapes of 56/8.")
add(8,'cartographer',[1036,1128,1205,1147],['wall-68','wall-69'],'low','design','Two decks without stairs have pale lines, on other maps full ones',
 "data-unreached makes these two outlines half as strong. The same decks without stairs are drawn in full on 56/1 (right deck of the north hall at 1040,800), 56/7 and 56/10 (north deck of the store at 925,1420). F-03 is for a whole part of a map nobody reaches, not for a deck in a chamber people walk in. Take data-unreached off both.")
json.dump({"format":"remapster-review-delta/1","summary":"The ten maps fit together: every passage is open on both sides and lies at the same place, and no floor is missing or drawn twice beyond the strips. What differs is the hand: the same halls with a rope bridge have brown pits on 56/3 and water on the others, in two colours, and only 56/3 and 56/9 have arrows at the one-way drops. Smaller differences are the sides of passages, inner doorways, the rims of the basins and dashes on the bridges of 56/10.","new":N,"changes":[]},open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Zone review r0, zone 56 (Periqia)

Looked at: all ten maps whole beside the game map, all 26 places where they meet from both sides, the halls with a rope bridge, the store chambers and the inner doors side by side. The passages fit. The findings are about one hand (Z-01).

## Unsure

- **Arrows at the one-way drops.** The heights show drops of about 4 to 11 yalms from the banks. That people can really step off there was not tested in the game; I went by 56/3 and 56/9, whose arrows say so. If they cannot, the arrows of those two maps are wrong instead. At two banks (56/9 at 805,1116 and 56/10 at 978,1243) the slope may be walkable upwards.
- **Colour of the basins.** The style guide does not say whether water in a mine's basin is a pond. I took the greener colour, which four of seven maps with water use.
- **Inner doors.** The width of 5 yalms is the game's box for the door. The gates of the store chambers show in the texture but are not in doors.md, so I raised none of them.
- **Solid or dashed sides of passages.** compose chose them. If the difference comes from compose, it may be better solved there than with data-covered on three maps.
- **Rocks in the lake.** 56/10's own data does not have them, only 56/8's, as they lie beyond the cut.
""")
from collections import Counter
print(len(N),Counter((n['severity']) for n in N)); 
for n in N: print(n['map'],n['role'],n['cell'],n['severity'],n['title'])
import re
for n in N:
    m=n['map'][3:]; s=open(f'maps/{m}/drawing.svg').read()+open(f'maps/{m}/decor.svg').read()
    for i in n['ids']:
        if f'id="{i}"' not in s: print('MISSING',m,i)
