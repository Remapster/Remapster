# floor of the drawing with no ground (over -3 yalm, L0 or L1) under it; which bits are deep?
import subprocess,json,re
from shapely.geometry import Polygon,Point
from shapely.ops import unary_union
s=open('out/drawing.svg').read()
fl=re.search(r'id="floor-1".*? d="([^"]*)"',s)[1]
R=[[tuple(map(int,p.split(','))) for p in re.findall(r'\d+,\d+',r)] for r in fl.split('Z') if r.strip()]
F=Polygon(R[0],R[1:]); shore=F.exterior
G=[]
for L in('L0','L1'):
  o=json.loads(subprocess.check_output(['./mgpy','measure.py','contour','860','930','1600','1300','--level','-3','--smooth','0','--tol','0.3','--min-area','60','--trim',L,'--json'],text=True))
  if L=='L0': print(str(o)[:300])
  its=o if isinstance(o,list) else o.get('pieces') or o.get('contours')
  for i in its:
    d=i['d']
    for r in re.split('[Zz]',d)[:1]:
      p=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+)[ ,](-?[\d.]+)',r)]
      if len(p)>3: G.append(Polygon(p).buffer(0))
g=unary_union(G).buffer(1).buffer(-1)
m=F.difference(g).buffer(-1).buffer(1)
for q in sorted(getattr(m,'geoms',[m]),key=lambda q:-q.area):
  dep=max(shore.distance(Point(c)) for c in q.exterior.coords) 
  if dep>3: print([round(v) for v in q.bounds],'area',round(q.area),'depth px',round(dep,1))
