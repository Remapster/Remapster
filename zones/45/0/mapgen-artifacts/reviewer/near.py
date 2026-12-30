import json
def pts(g):
    c=g['coordinates']
    def r(c):
        if isinstance(c[0],(int,float)): yield c
        else:
            for x in c: yield from r(x)
    return list(r(c))
for f in ['barriers.geojson','stops.geojson','features.geojson']:
    d=json.load(open(f))
    for x in d['features']:
        if any(1145<=p[0]<=1190 and 580<=p[1]<=650 for p in pts(x['geometry'])): print(f,x.get('id'),x['properties'],pts(x['geometry'])[:6])
def inside(p,ring):
    s=False
    for (x1,y1,*_),(x2,y2,*_) in zip(ring,ring[1:]+ring[:1]):
        if (y1>p[1])!=(y2>p[1]) and p[0]<(x2-x1)*(p[1]-y1)/(y2-y1)+x1: s=not s
    return s
for f in ['walkable.geojson','reachable.geojson']:
  try: d=json.load(open(f))
  except Exception as e: print(f,e);continue
  for y in (593,603,615,627,637):
    r=[]
    for x in range(1155,1181,3):
      h=False
      for ft in d['features']:
        g=ft['geometry']; P=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']] if g['type']=='Polygon' else []
        for q in P:
          if inside((x,y),q[0]) and not any(inside((x,y),h2) for h2 in q[1:]): h=True
      r.append('#' if h else '.')
    print(f,y,''.join(r))
