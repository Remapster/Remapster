import json
s=open('scratch/draw.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r('data-covered="yes"','data-covered="no"')
r("ctx={","""w('west-halls','ledge-t16069',"798,989 804,986 808,989 813,990 816,993 815,997 812,1000 804,1003 799,1001 797,996",True)
w('great-hall','ledge-434',"1003,979 1006,977 1009,981 1008,985 1003,988 1001,985",True)
w('great-hall','ledge-435',"999,998 1003,997 1006,1000 1005,1005 1001,1010 998,1008",True)
w('great-hall','ledge-436',"1102,998 1109,998 1115,997 1117,1000 1115,1005 1108,1005 1104,1003",True)
w('great-hall','ledge-437',"1124,1002 1127,1000 1131,1002 1136,1005 1134,1008 1128,1009",True)
w('south-tunnels','ledge-t56071',"980,1369 986,1366 993,1366 996,1371 994,1379 988,1382 980,1379 977,1374",True)
ctx={""")
r("u=unary_union(fl);","""u=unary_union(fl)
for a,i,q,c,x in W:
    if i.startswith('ledge'):
        l=Polygon(q); assert l.is_valid and u.contains(l),i
        u=u.difference(l)
""")
open('scratch/draw.py','w').write(s)
h=[e for e in json.load(open('out/handoff.json')) if not e['id'].startswith('pool-') and e['id']!='small-pools']
for e in h:
    if e['id']=='lava-pools':
        e['text']="All eleven lava pools now have one drawing, as on 63/2 and 63/4: a closed wall line with the floor cut out inside it. Until they are filled they show bare paper. Decorator: fill each with rm-f-canopy up to its line, and take out your thin edges pool.west, pool.hall-1 to pool.hall-4 and pool.south. The lines are ledge-431 to ledge-437, ledge-t39db3, ledge-t4f631, ledge-t16069 (west) and ledge-t56071 (south). In the three big ones the lava is C-shaped: the rock it bends round is hall floor, so put no lava on it. The rocks in the two round ones stay yours. The lines carry no pit or hole mark, so that compose does not fill them brown."
        e['applies_to']={"box":[797,976,1142,1383]}
    if e['id']=='gates': e['text']="A rock gate stands across each of the four passages in the zone's geometry. The ways on have solid sides all the same, as on 63/2 and 63/3 (F005). The game map closes and rounds these ends."
h.append({"id":"pools-by-wall","for":["decorator","reviewer"],"text":"The four small pools at the hall wall, ledge-434 to ledge-437, are drawn 1 to 3 px further from the wall than in the data, so that their line and the wall do not run into one.","applies_to":{"box":[996,976,1137,1012]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
