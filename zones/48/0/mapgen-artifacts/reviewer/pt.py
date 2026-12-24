import json
d=json.load(open('walkable.geojson'))
def inr(x,y,r):
    c=False
    for i in range(len(r)):
        x1,y1=r[i-1][:2];x2,y2=r[i][:2]
        if (y1>y)!=(y2>y) and x<(x2-x1)*(y-y1)/(y2-y1)+x1: c=not c
    return c
def at(x,y):
    o=[]
    for f in d['features']:
        g=f['geometry']; ps=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']] if g['type']=='Polygon' else []
        for p in ps:
            if inr(x,y,p[0]) and not any(inr(x,y,h) for h in p[1:]): o.append({k:v for k,v in f['properties'].items() if not isinstance(v,(list,dict))})
    return o
for n,x,y in [('dbN',960,860),('dbW',860,960),('stall1',1260,908),('stall2',1328,908),('stall3',1260,1014),('stall4',1332,1010),('stallG',1147,1184),('canopyMain',960,1472),('canopyW',926,1472),('canopyS',960,1506),('basinflame',1200,720),('pool',1203,717),('post',1186,733),('hall',1550,740),('goldN',945,1190),('goldS',967,1245),('goldG',1245,1210),('chocobo alc',868,1216),('cul',1267,1061)]:
    print(n,at(x,y))
