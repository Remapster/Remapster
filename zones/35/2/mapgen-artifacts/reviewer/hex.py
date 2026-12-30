import json
for f in json.load(open('stops.geojson'))['features']:
    g=f['geometry']['coordinates']
    while isinstance(g[0][0],list): g=g[0]
    if all(868<q[0]<950 and 550<q[1]<602 for q in g): print([[round(v,1) for v in q] for q in (g[0],g[-1])],f['properties'])
from PIL import Image
def pt(p,x,y):
    r=False
    n=len(p);j=n-1
    for i in range(n):
        if (p[i][1]>y)!=(p[j][1]>y) and x<(p[j][0]-p[i][0])*(y-p[i][1])/(p[j][1]-p[i][1])+p[i][0]: r=not r
        j=i
    return r
for fn in('walkable.geojson','reachable.geojson'):
    fs=json.load(open(fn))['features']
    row=[]
    for x in range(876,960,4):
        hit=[]
        for f in fs:
            g=f['geometry'];ps=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']] if g['type']=='Polygon' else []
            if any(pt(p[0],x,576) and not any(pt(h,x,576) for h in p[1:]) for p in ps): hit.append(str(f['properties'].get('piece',f['properties'].get('id','y')))+('d' if f['properties'].get('doubtful') else ''))
        row.append((x,hit))
    print(fn,row)
