import json
s=open('scratch/build.py').read()
s=s.replace("d=lambda p","P3=[(1043,1323),(1047,1325),(1050,1328),(1048,1331),(1043,1331),(1040,1327)]\nd=lambda p",1)
s=s.replace('{d(P2," Z")}"/>','{d(P2," Z")} {d(P3," Z")}"/>').replace("('wall-2',P2))","('wall-2',P2),('wall-3',P3))")
open('scratch/build.py','w').write(s)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='rock-pillars-drawn':
        e['text']="The three small closed outlines in the south hall, wall-1, wall-2 and wall-3, are rock pillars, about 16 to 20 square yalms each, so over the 9 of W-08. The floor is open round them. They are no holes or pits and carry no mark. The game map does not draw them. walkable.geojson counts the inside of wall-3 as floor, but it is rock up to 44 yalm."
        e['applies_to']={"box":[1038,1286,1104,1360]}
json.dump(h,open('out/handoff.json','w'),indent=1)
a=6; P=[(1043,1323),(1047,1325),(1050,1328),(1048,1331),(1043,1331),(1040,1327)]
A=abs(sum(P[i][0]*P[(i+1)%a][1]-P[(i+1)%a][0]*P[i][1] for i in range(a)))/2/2.56
print('yalm2',A)
json.dump([{"id":"F001","reply":"fixed","text":f"The column is outlined as wall-3, a closed natural line, and its inside is taken out of the floor. In the height map it rises from about 28 to 44.5 yalm; the outline follows its foot, about {A:.0f} square yalms. No hole or pit mark. I measured five other mounds, two of them in this hall beside it and two in the halls to the north: none rises over 34 yalm, so they stay without a line.","changed":["wall-3","floor-1"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("round r0","round r1").replace("- There were no remarks and no findings.","- F001, fixed: the third rock pillar of the south hall, at (1045, 1327), now has its outline, wall-3, and the floor is open round it. Nothing else in the drawing changed.\n- There were no remarks.").replace("The two rock pillars in the south hall are","The three rock pillars in the south hall are")
open('out/report.md','w').write(r)
