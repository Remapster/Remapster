import re,json
p='out/drawing.svg'; s=open(p,encoding='utf-8',newline='').read()
k=s.index('id="floor-30"'); e=s.index('/>',k); s=s[:k]+s[k:e].replace('1141,','1140,')+s[e:]
open(p,'w',encoding='utf-8',newline='').write(s)
p='out/handoff.json'; h=json.load(open(p,encoding='utf-8'))
h=[x for x in h if x['id']!='northeast-land']
def a(i,f,b,t,meant=False):
    x={"id":i,"for":f,"applies_to":{"box":b},"text":t}
    if meant: x["meant"]=True
    h.append(x)
a("northeast-land",["decorator","reviewer"],[1222,518,1410,716],"Nobody can reach the northeast land (J-4 to K-6), so its lines are pale on purpose (remark north-east-land-unreached, F-03); its floor stays as it is. People can only jump down from it at ledge-21. Pale: wall-td4929, wall-t9bd5f, wall-tc1dce, wall-t80fca, wall-20, and the pieces wall-t13adb.1 and wall-tf47cf.1 above the step. The ledge, and wall-t13adb and wall-tf47cf below it, keep full strength.",True)
a("neighbour-caves-west",["decorator","reviewer"],[640,955,838,1086],"Caves of map 54/8, drawn here on purpose and paler (remark neighbour-caves-west-south): floor-29 with wall-65, wall-66 and wall-67. The floor ends 5 px short of this map's floor at the three openings on purpose, so svgq reach calls it an island; people walk through. Line 2 of the remark is drawn as two lines, wall-66 and wall-67, as it would have crossed the opening at 832,1056. The remark wants no name and no arrow for these caves. The markers map_n, map_o and map_p now lie on or beside this floor.",True)
a("neighbour-caves-south",["decorator","reviewer"],[1030,1280,1150,1400],"The way through map 54/7, drawn here on purpose and paler (remark neighbour-caves-west-south): floor-30 with wall-68, wall-69 and wall-70. It keeps 5 px away from this map's floor at both openings. The tunnel to the west ends open at x 1078 on purpose, with no line across. No name and no arrow for it. The marker map_h at 1131,1390 now lies on this floor.",True)
a("floor-25-replaced",["editor","reviewer"],[1106,1369,1146,1383],"floor-25 was changed on master (its sides made solid, data-covered no) and the run asks to keep that change, but remark neighbour-caves-west-south names floor-25 among the short ways to take out. Both cannot hold: with floor-25 left in, compose fades out the west half of the new way and draws a line across the tunnel's end. The remark was followed; the sides at this opening are solid lines still, only paler. If floor-25 was meant to stay, floor-30 with wall-68, wall-69 and wall-70 has to go and floor-24 has to come back.")
a("landing-inlet",["decorator","reviewer"],[960,1215,1000,1250],"The shore beside the landing of the south wreck now runs further southwest round the hollow (remark landing-hollow): wall-t6fefa by 989,1228; 985,1236; 975,1243; 969,1238; 967,1230 to the hull at 973,1220. There is no floor inside it, so the water has to reach in there. The east corner of the landing's planks, floor-20, is cut back to the new bank, by up to 5 px, so that no floor lies on the water.")
json.dump(h,open(p,'w',encoding='utf-8'),indent=2,ensure_ascii=False)
json.dump([{"id":"F012","reply":"fixed","text":"Both corners of floor-26 now end under the shore line: the north one at 1265,1123, on the end of wall-t9603a, the south one at 1272,1142, under wall-14. Enlarged 14 times, the preview shows no floor on the water and no speck of water inside. The rest of the way is unchanged.","changed":["floor-26"]}],open('out/replies.json','w'),indent=1)
p='out/report.md'; o=open(p,encoding='utf-8').read(); t=o[o.index('## How it was drawn'):]
def cut(start):
    global t; n=re.sub(r'(?m)^- '+re.escape(start)+r'.*\n','',t); assert n!=t,start; t=n
cut('The northeast land (J-4 to K-5)'); cut('The ways past the five tunnel mouths')
t=t.replace('The script is `scratch/build.py`, its shapes `scratch/data.py`.','')
t=t.replace("## Unsure\n","""## Unsure

- floor-25, see above: whether its change on master was meant to outlive the remark.
- The remark's lines for the neighbouring caves were taken as given. This folder has no data of maps 54/7 and 54/8, and I did not compare the lines with a 3D view of the zone.
- At each opening to those caves a strip of 5 px without floor shows faintly when enlarged. The remark asks for that distance.
""",1)
new="""# Cartographer, 54/11 Arrapago Reef, round r0 of the regeneration run

## Remarks

- **landing-hollow**: done. The shore (wall-t6fefa) runs round the hollow by the points of the remark and ends on the hull at 973,1220. The east corner of the landing's planks (floor-20) lay up to 5 px beyond the new bank, so it is cut back to it. The rest of the landing, ledge-6 and the floor to the south are unchanged.
- **neighbour-caves-west-south**: done. (A) is floor-29 with wall-65 to wall-67, (B) is floor-30 with wall-68 to wall-70. Line ends were moved by 1 or 2 px onto the ends of this map's walls. Line 2 is drawn in two pieces, as in one piece it would close the opening at 832,1056. floor-21 to floor-25 are taken out.
- **north-east-land-unreached**: done. The two walls are split at ledge-21, and the pieces above it have the ids wall-t13adb.1 and wall-tf47cf.1. They and the five other lines named are pale.
- **neck-steps**: done in the last run and unchanged.

## A conflict to decide: floor-25

This run asks to keep floor-25 as changed on master (solid sides). The remark neighbour-caves-west-south names it among the pieces to take out. I tried both. With floor-25 left in, the west half of the new way fades out and a line closes the tunnel's end. I followed the remark, so floor-25 is gone. The sides at that opening are solid lines still, but pale. The change itself is not turned back to dashes.

## Finding

- **F012**: fixed. Both corners of floor-26 end under the shore line.

What follows is from the last runs, with new points under Unsure.

"""
open(p,'w',encoding='utf-8').write(new+t)
