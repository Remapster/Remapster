import json
d=json.load(open('walkable.geojson'))
def inside(x,y,r):
    c=False
    for (x1,y1),(x2,y2) in zip(r,r[1:]):
        if (y1>y)!=(y2>y) and x<(x2-x1)*(y-y1)/(y2-y1)+x1: c=not c
    return c
P=[]
for f in d['features']:
    if f['properties']['level']: continue
    g=f['geometry']; P+= [g['coordinates']] if g['type']=='Polygon' else g['coordinates']
out=[]
y=170.5
while y<360:
    x=160.5
    while x<386:
        if any(inside(x,y,p[0]) and not any(inside(x,y,h) for h in p[1:]) for p in P): out+=[x,y]
        x+=2
    y+=2
print(*out)
