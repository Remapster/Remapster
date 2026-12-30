import json,sys
def pip(p,ring):
  x,y=p;c=False
  for (a,b),(d,e) in zip(ring,ring[1:]+ring[:1]):
    if (b>y)!=(e>y) and x<(d-a)*(y-b)/(e-b)+a: c=not c
  return c
def load(f):
  o=[]
  for ft in json.load(open(f))['features']:
    g=ft['geometry'];P=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']] if g['type']=='Polygon' else []
    o+=[(p,ft['properties']) for p in P]
  return o
R=load('reachable.geojson');W=load('walkable.geojson')
def hit(S,p): return [q for r,q in S if pip(p,r[0]) and not any(pip(p,h) for h in r[1:])]
x0,y0,x1,y1,s=map(int,sys.argv[1:])
print('cols',x0,x1)
for y in range(y0,y1,s):
  print(y,''.join('R' if hit(R,(x+.5,y+.5)) else 'w' if hit(W,(x+.5,y+.5)) else '.' for x in range(x0,x1,s)))
