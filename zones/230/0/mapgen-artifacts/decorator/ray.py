import re
from shapely.geometry import LineString,Point
s=open('drawing.svg').read();W=[]
for m in re.finditer(r'<path id="([^"]+)"[^>]*data-layer="(walls|walls-hidden|interiors)"[^>]* d="([^"]+)"',s):
    if m[1]=='floor-64': continue
    for sub in m[3].split('M')[1:]:
        p=[tuple(map(float,q.split(','))) for q in re.findall(r'[\d.]+,[\d.]+',sub)]
        if len(p)>1: W.append((m[1],LineString(p)))
R=[]
for bx in range(490,900,8):
  for ex in range(688,718,4):
    for ey in range(930,996,8):
      l=LineString([(bx,565),(ex,ey)])
      n=0;run=0;ids=[]
      for i,w in W:
        g=l.intersection(w)
        if not g.is_empty: n+=len(getattr(g,'geoms',[g]));ids.append(i)
        run+=l.intersection(w.buffer(5)).length
      R.append((n,round(run),bx,ex,ey,ids))
R.sort(key=lambda r:(r[0],r[1]))
for r in R[:6]: print(r)
print(sorted([r for r in R if r[2]<600],key=lambda r:(r[0],r[1]))[:4])
