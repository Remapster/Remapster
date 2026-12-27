import json,pickle,re
from shapely.geometry import Polygon,LineString,box
from shapely.ops import unary_union
u=pickle.load(open('scratch/u.pkl','rb'))
f=json.load(open('scratch/outl.json'))['floors'][0]
subs=[s for s in re.split(r'(?=M)',f['d']) if s.strip()]
P=[]
for s in subs:
    n=[float(x) for x in re.findall(r'-?\d+\.?\d*',s)]
    P.append(Polygon(list(zip(n[::2],n[1::2]))).buffer(0))
P.sort(key=lambda p:-p.area)
sil=P[0]
for h in P[1:]:
    if h.area>92: print('silhole',round(h.area),[round(v) for v in h.bounds]); sil=sil.difference(h)
full=unary_union([sil,u]).buffer(0)
w=[g for g in full.difference(u).buffer(-1.5).buffer(1.5).geoms if g.area>500]
for g in w: print('water',round(g.area),[round(v) for v in g.bounds])
print(full.geom_type)
for g in getattr(full,'geoms',[full]):
  print(round(g.area),[round(v) for v in g.bounds],[(round(Polygon(r).area),[round(v) for v in r.bounds]) for r in g.interiors if Polygon(r).area>92])
pickle.dump((full,w),open('scratch/full.pkl','wb'))
