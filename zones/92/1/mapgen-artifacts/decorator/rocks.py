import json
g=json.load(open('walkable.geojson'))
polys=[]
for f in g['features']:
    if f['properties'].get('level')!=0 or f['properties'].get('kind')!='walkable': continue
    c=f['geometry']['coordinates']
    polys+= [(f['properties'],p) for p in ([c] if f['geometry']['type']=='Polygon' else c)]
def inr(r,x,y):
    s=False
    for (a,b),(c,d) in zip(r,r[1:]+r[:1]):
        if (b>y)!=(d>y) and x<(c-a)*(y-b)/(d-b)+a: s=not s
    return s
def at(x,y):
    return [str(p.get('piece')) for p,q in polys if inr([v[:2] for v in q[0]],x,y) and not any(inr([v[:2] for v in h],x,y) for h in q[1:])]
for n,x0,y0,x1,y1 in [('basin',780,1130,870,1250),('pit',676,1325,736,1375),('north',1256,750,1310,775),('e1',1436,855,1454,875),('e2',1230,880,1250,920),('e3',1435,990,1455,1003),('w',1176,1008,1192,1026),('nwroom',750,1110,775,1130)]:
    print(n,x0,y0)
    for y in range(y0,y1,3): print('%5d '%y+''.join(('.' if '0' in at(x,y) else 'o' if at(x,y) else '#') for x in range(x0,x1,2)))
