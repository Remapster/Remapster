import json
p='scratch/draw.py';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("1395,839 1401,845 1409,845 1409,875 1402,884 1392,891 1386,884 1383,878 1370,876","1395,839 1393,845 1386,851 1385,858 1388,863 1397,866 1409,865 1409,878 1399,878 1390,881 1383,879 1370,876")
r("1409,845 1409,875 1447,880 1447,842","1409,865 1409,878 1447,878 1447,865")
r("'773,1316 780,1332')]","'773,1316 780,1332'),('wreck','rm-s-wall_built','741,1314 746,1324'),('wreck','rm-s-wall_built','749,1330 755,1343')]")
open(p,'w').write(s)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='passages-open': e['text']=e['text'].replace("the beach to 55/8 at (1409,860)","the gap between two rocks to 55/8 at (1409,871)")
    if e['id']=='wreck-stairs': e['text']=e['text'].replace("The short ledge","A short flight at about (748,1327) leads up to the stern platform, between two short ledges. The short ledge")
h.append({"id":"east-mouth","for":["decorator","reviewer"],"text":"The mouth to 55/8 is the gap between two rocks at y 865 to 878. Both rocks are in the data of 55/8 only, so this map's pictures show open beach where the coast now runs. A third rock, taken as door _1jr, closes the gap in the full geometry; it is left out like the one at door _1jo. The game map's coast line running south-west from about (1388,885) is left out.","applies_to":{"box":[1382,838,1448,892]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([
{"id":"F002","reply":"fixed","text":"The mouth is now 13 px, y 865 to 878 at x 1409, and the strip past it goes on at that width. North and south of it the coast follows the west foot of the two rocks, so the beach under them is gone. The view of 55/8 shows a third rock in the gap itself; I take it for the closing rock of door _1jr and left the way open, as at door _1jo.","changed":["floor-7","floor-12"]},
{"id":"F001","reply":"fixed","text":"Two short built ledges from the hull, along the step of 1.5 yalm: (741,1314) to (746,1324) and (749,1330) to (755,1343). The way up between them is open.","changed":["ledge-4","ledge-5"]}],open('out/replies.json','w'),indent=1)
t=open('out/report.md').read()
t=t.replace("r0\n\nNo remarks and no findings in this round.","r1\n\n## This round\n- F002, fixed: the east mouth is the 13 px gap between the two rocks, and the coast follows their west foot.\n- F001, fixed: two ledges at the wreck's stern platform, open at the stairs between them.\n\nThe rest is as in r0.")
t=t.rstrip()+"\n- The third rock in the east mouth: taken for the closing rock of door _1jr from the 3D view, not from a named object.\n"
open('out/report.md','w').write(t)
