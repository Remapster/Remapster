import json,math
d=json.load(open('walkable.geojson'))
polys=[]
for x in d['features']:
    g=x['geometry']
    for q in ([g['coordinates']] if g['type']=='Polygon' else g['coordinates']): polys.append((x['properties'],q))
def ins(p,r):
    x,y=p;c=False
    for (a,b),(e,f) in zip(r,r[1:]+r[:1]):
        if (b>y)!=(f>y) and x<(e-a)*(y-b)/(f-b)+a:c=not c
    return c
def at(x,y):
    s=set()
    for p,q in polys:
        if ins((x,y),q[0]) and not any(ins((x,y),h) for h in q[1:]): s.add((p['level'],p['piece'],tuple(p['h'])))
    return s
for dx in (0,320):
    print('chamber',dx)
    for y in range(1484,1540,2):
        print(y,''.join((lambda s:'#' if any(l==1 for l,_,_ in s) else '.' if s else ' ')(at(x+dx+.3,y+.3)) for x in range(880,960)))
