import json,subprocess,shapely
from shapely.geometry import shape,Polygon,Point
d=json.load(open('walkable.geojson'))
H=[Polygon(r) for f in d['features'] for r in shape(f['geometry']).interiors]
pts=[(1013,754),(978,916),(974,904),(597,1074),(587,1102),(616,1138),(628,1134),(620,1170),(631,1166),(939,1390),(914,1396),(910,1384),(942,1416),(946,1428),(878,1387),(882,1400)]
def area(p): x,y=p; return 'kazham-valley' if y<800 else 'glade-h7' if y<1000 and x>900 else 'west-valley' if x<700 else 'south-valley'
def run(*a):
    r=subprocess.run(['./mgpy','svgq.py',*a],capture_output=True,text=True);print((r.stdout+r.stderr).strip()[:160]);assert r.returncode==0
def P(c,z=False): return 'M'+' L'.join(f'{x},{y}' for x,y in c)+(' Z' if z else '')
for p in pts:
    h=min((q for q in H if 8<q.area<40),key=lambda q:q.distance(Point(p)))
    assert h.distance(Point(p))<1.5,p
    g=h.convex_hull.buffer(.8 if h.area<15 else 0,join_style=2).simplify(.7)
    c=[]
    for x,y in g.exterior.coords[:-1]:
        v=(round(x),round(y))
        if v not in c:c.append(v)
    run('add',area(p),f'<path id="auto" class="rm-s-wall" data-layer="walls" data-kind="hole" d="{P(c,True)}"/>'.replace(' data-kind="hole"','').replace('id="auto"','id="ledge-%d"'%(22+pts.index(p))))
# F004
ring=[(819,1090),(822,1092),(822,1096),(819,1098),(816,1095),(816,1092)]
run('add','maze-centre',f'<path id="auto" class="rm-s-wall" data-layer="walls" d="{P(ring,True)}"/>')
run('set','ledge-1','d=M836,1079 L830,1079 L823,1080 L820,1086 L819,1090');run('set','ledge-2','d=M822,1096 L823,1101')
# F003
o=[(1484,1001),(1492,1009),(1494,1019),(1490,1030),(1483,1039),(1475,1043),(1464,1040),(1456,1040),(1450,1042),(1440,1043),(1431,1039),(1423,1031),(1419,1021),(1420,1010),(1427,1001)]
cl=[(1432,1002),(1437,1007),(1444,1008),(1453,1014),(1476,1007),(1480,1002)]
run('add','gemini-falls',f'<path id="auto" class="rm-s-wall" data-layer="walls" data-unreached="1" d="{P(o)}"/>')
run('add','gemini-falls',f'<path id="floor-72" class="rm-f-floor_field" data-layer="floor-L0" data-unreached="1" d="{P(o+cl,True)}"/>','--after','floor-10')
# the cave under the outpost valley
c=[(850,1386),(857,1387),(862,1389),(867,1388),(871,1386),(872,1381),(879,1380),(885,1383),(888,1390),(892,1394),(890,1399),(884,1402),(884,1410),(882,1415),(888,1418),(888,1424),(884,1426),(880,1423),(878,1415),(875,1408),(877,1401),(880,1396),(878,1393),(868,1395),(862,1397),(854,1395)]
run('add','south-valley',f'<path id="auto" class="rm-s-trail" data-layer="walls" data-unreached="1" d="{P(c)}"/>')
