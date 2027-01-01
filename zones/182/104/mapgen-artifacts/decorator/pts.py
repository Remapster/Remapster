import json
def inring(x,y,r):
  c=False
  for i in range(len(r)):
    (a,b),(d,e)=r[i-1][:2],r[i][:2]
    if (b>y)!=(e>y) and x<(d-a)*(y-b)/(e-b)+a: c=not c
  return c
for f in('walkable','reachable'):
  d=json.load(open(f+'.geojson'))
  def hit(x,y):
    for ft in d['features']:
      g=ft['geometry']; P=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']] if g['type']=='Polygon' else []
      for p in P:
        if inring(x,y,p[0]) and not any(inring(x,y,h) for h in p[1:]): return 1
    return 0
  print(f,d['features'][0]['properties'],{k:hit(*k) for k in [(776,927),(776,841),(734,884),(818,884),(746,928),(806,928),(806,840),(746,840),(776,915),(1256,1370),(1244,1366)]})
