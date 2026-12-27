import json,re
N=[]
def add(m,role,box,ids,sev,cat,title,text):
    x=(box[0]+box[2])/2-64;y=(box[1]+box[3])/2-64
    cell=f"{'ABCDEFGHIJKLMNO'[int(x//128)]}-{int(y//128)+1}/{'abcd'[int(x%128//32)]}{int(y%128//32)+1}"
    src=open(f'maps/{m}/drawing.svg').read()+open(f'maps/{m}/decor.svg').read()
    for i in ids: assert f'id="{i}"' in src,(m,i)
    N.append(dict(map=f'55/{m}',role=role,cell=cell,box=box,ids=ids,severity=sev,category=cat,title=title,text=text))
C='cartographer';D='decorator'
add(1,C,[1350,1260,1396,1318],['floor-22'],'medium','correctness','The passage south to 55/2 is twice as wide as on 55/2',
 "Map 1 leaves the mouth about 28 px wide (x 1358 to 1386). 55/2 draws the same mouth as a gap of about 13 px between two rocks (its px 991 to 1003, y 1200), which is x 1375 to 1387 here. The rocks are in 55/2's height map and in the 3D view of the whole zone, seen from this side; the data of map 1 alone does not have them. Right: the way narrows to the gap between the rocks, x 1375 to 1387 at y 1264, and the strip past it (floor-22) goes on at that width.")
add(7,C,[1385,838,1447,882],['floor-12'],'medium','correctness','The east passage to 55/8 is twice as wide as on 55/8',
 "Map 7 leaves the mouth about 32 px high (y 844 to 877). On 55/8 the same mouth is a gap of about 13 px between two rocks (its px y 609 to 622 at x 1212), which is y 865 to 878 at x 1404 here. The height map of 55/8 shows both rocks, and the 3D view of the whole zone shows rock in the mouth; the data of map 7 alone does not have it. Right: the way narrows to that gap, and the strip past it (floor-12) goes on at that width.")
add(6,C,[772,1133,828,1210],['floor-7','floor-15','wall-41'],'medium','wrong','Floor runs open to 55/2 where 55/2 has a closed rock',
 "floor-7 and its strip floor-15 look like a passage south, with full dark walls that fade out. The same spot on 55/2 (its px 1028 to 1070, 619 to 653) is a closed rock, 10 to 15 yalms high in its height map. On this map wall-40 and wall-41 also shut the patch off from the floor to the north, so no way leads in or out. Right: no open strip here. Draw the rock as 55/2 does, closed, at x 772 to 814, y 1131 to 1165, with the coast going on from it.")
add(8,C,[970,1268,1026,1314],['floor-113'],'medium','wrong','The low shore fades out as a passage to 55/4, which has none there',
 "floor-113 leads the low shore south and fades out like a passage. 55/4 shows no floor and no opening there. In the data of 55/4 the floor goes on only to its px y 787 (y 1299 here) and ends at the rock; the next shore on 55/4 begins 25 px farther south and is drawn as out of reach. A player looks on 55/4 for a way that is not there. Right: keep this last piece of floor on map 8 and close it with a wall at its real end, about y 1299, from x 972 to 1000, narrowing to the coast at about x 992, y 1304.")
add(8,C,[1182,810,1214,910],['floor-61','floor-64','floor-67','floor-70'],'medium','missing','The four wrecks have no ledge at the stern deck, unlike those of the other maps',
 "All wrecks of the zone are the same ship. Its stern deck lies about 3 yalms above the middle deck, and only the stern stairs lead up (compare the 3D views at 1200,825 here and at 1105,900 on 55/4). 55/4, 55/5, 55/7 and 55/9 draw that drop as a line across the ship that leaves the stairs open; map 8 draws none on any of its four, so the deck reads as flat. Right: on each wreck one built line across the ship at the stern stairs, open at the stairs, as wall-59 and wall-60 on 55/4. Also at: 1137,660; 873,1114; 1082,1220.")
add(2,C,[1056,1140,1152,1204],['ledge-8','ledge-9','ledge-10'],'medium','correctness','The wreck has no ledge across at its stern stairs and is drawn unlike the others',
 "The wreck is the same ship as on the other maps. Here ledge-8, ledge-9 and ledge-10 run along its sides, as a second outline, and nothing crosses the ship at the stern stairs (about 1114,1184), where the stern deck lies about 3 yalms above the middle deck. 55/4, 55/5, 55/7 and 55/9 have one line across there, open at the stairs, and nothing along the sides. Right: the same drawing here, with both gangways left open.")
s="The wreck is the same ship as on 55/4, 55/5, 55/7 and 55/9, which draw its hull, the stairs and one line across at the stern deck. "
e=" One drawing for one landmark: leave the line across, open at the stairs, and take out the lines named here that run along the sides."
add(1,C,[1172,1120,1210,1150],['ledge-tf1f29','wall-38'],'low','design','The wreck has extra lines along its stern deck',s+"Here ledge-tf1f29 and the long part of wall-38 also run along the sides, like a cabin."+e)
add(3,C,[930,902,975,939],['ledge-71','ledge-72','ledge-76','ledge-77'],'low','design','Both wrecks have extra lines along the stern deck',s+"Here ledge-71 and ledge-72, and on the south wreck (at 988,1212) ledge-76 and ledge-77, also run along the sides, like a cabin."+e)
add(6,C,[955,1368,996,1412],['ledge-6','ledge-7'],'low','design','The wreck has extra lines along its stern deck',s+"Here ledge-6 and the long part of ledge-7 also run along the sides, like a cabin."+e)
add(6,D,[984,1338,1020,1376],['wreck.hatch-1','wreck.hatch-2'],'low','design','Hatches on this wreck only',"wreck.hatch-1 and wreck.hatch-2 are drawn on this wreck, but on none of the same ships on the other maps, which have the same gratings in the texture. One drawing for one landmark: leave these two out.")
t=" All these tunnels have rock over them in the 3D view. Right: dashed sides on both maps (data-covered=\"yes\" on the strips named here)."
for m,b,i,x in((1,[1047,602,1126,681],['floor-20','floor-21'],"The strips north to 55/9 and east to 55/2 have solid sides; 55/9 and 55/2 draw the same two tunnels with dashed ones."),
 (2,[985,540,999,578],['floor-3'],"The strip north to 55/6 has solid sides; 55/6 draws the same tunnel with dashed ones."),
 (4,[983,795,1000,833],['floor-2'],"The strip north to 55/8 has solid sides; 55/8 draws the same tunnel with dashed ones."),
 (6,[1213,983,1250,1000],['floor-11','floor-12'],"The strips east to 55/7 and west to 55/9 (at 559,991) have solid sides; 55/7 and 55/9 draw the same two tunnels with dashed ones."),
 (9,[1342,727,1380,745],['floor-22','floor-23'],"The strips east to 55/10 and, at 1234,992, to 55/6 have solid sides; 55/10 and 55/6 draw the same two tunnels with dashed ones.")):
    add(m,C,b,i,'low','design','Tunnel passages solid here, dashed on the other map',x+t)
json.dump({"format":"remapster-review-delta/1","summary":"The ten maps fit together well: every passage is at the same place on both maps and open, and coast, water and walls look like one hand. Two mouths are twice as wide on one map as on the other, two ways fade out towards a map that has none there, and the wrecks, all the same ship, are drawn in several ways. There are no labels on any map, as on the game maps.","new":N,"changes":[]},open('out/review-delta.json','w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Zone review r0, zone 55 (Ilrusi Atoll)

%d findings: %d medium, %d low. All ten maps were looked at whole beside the game map, and the passages between them from both sides.

## What I am unsure of

- **Rocks in two mouths (55/1 to 55/2, 55/7 to 55/8).** The rocks are only in the data of 55/2 and 55/8. Something the game lists as a door stands in each gap; I took the gap between the rocks as the way.
- **Rock between 55/6 and 55/2.** I trust 55/2, where the rock is in the height map. The walkable floor of 55/6 has a patch there.
- **Low shore on 55/8 towards 55/4.** I did not find out whether people can get down there other than by a drop. If they cannot, its lines should be paler as well.
- **Wrecks.** I took the drawing of 55/4, 55/5, 55/7 and 55/9 as the model because most maps have it. The editors may prefer the one with the stern deck outlined. Then the other maps change instead.
- **Dashed or solid tunnels.** On 55/1 the cartographer set solid on purpose, on 55/7 dashed. I followed the style guide: dashed where rock lies over the way.
- **Upper level on 55/6 (about 930,925).** People may be able to drop from it to both sides. Other maps have a red arrow at such drops, this one has none. I could not tell whether it was left out on purpose, so it is no finding.
"""%(len(N),sum(n['severity']=='medium' for n in N),sum(n['severity']=='low' for n in N)))
for n in N: print(n['map'],n['cell'],n['severity'],n['title'])
assert not re.search(r'\bart\b',open('out/review-delta.json').read())
