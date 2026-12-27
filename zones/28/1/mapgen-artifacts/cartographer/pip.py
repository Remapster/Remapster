import json
d=json.load(open('walkable.geojson'))
def inr(x,y,r):
  c=False
  for i in range(len(r)):
    x1,y1=r[i-1][:2];x2,y2=r[i][:2]
    if (y1>y)!=(y2>y) and x<(x2-x1)*(y-y1)/(y2-y1)+x1:c=not c
  return c
pts={'inner NW':(1040,1008),'inner NW2':(1040,1040),'line y992':(1040,992),'pillar':(1056,992),'door sb':(1056,976),'door sc':(1024,1040),'door sd':(1072,1056),'ring':(975,975),'inner N':(1136,1010),'N line':(1136,992),'door sh':(1104,992),'inner SE':(1265,1140),'shaft':(826,1152)}
for n,(x,y) in pts.items():
  o=[]
  for f in d['features']:
    g=f['geometry'];ps=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
    if any(sum(inr(x,y,r) for r in p)%2 for p in ps):o.append(f['properties'].get('piece'))
  print(n,o)
