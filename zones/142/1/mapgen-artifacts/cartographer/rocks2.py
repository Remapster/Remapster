import json,re
from shapely.geometry import shape,Polygon,Point
t=open('out/drawing.svg').read()
holes=[Polygon(r) for f in json.load(open('walkable.geojson'))['features'] for p in getattr(shape(f['geometry']),'geoms',[shape(f['geometry'])]) for r in p.interiors]
area={'great-cave':[(1322,885),(1266,944),(1234,912),(1173,969),(1142,938)],'north-east-cave':[(1493,726),(1489,784)],'middle-cave':[(976,1134)]}
n=12
for a,pts in area.items():
  add=''
  for c in pts:
    h=min(holes,key=lambda q:q.centroid.distance(Point(c)))
    s=h.buffer(.5).simplify(1.3); q=[(round(x),round(y)) for x,y in s.exterior.coords][:-1]
    q=[p for i,p in enumerate(q) if p!=q[i-1]]
    print(n,a,c,round(h.area/2.56,1),q)
    add+=f'<path id="ledge-{n}" class="rm-s-wall" data-layer="walls" d="M'+' L'.join(f'{x},{y}' for x,y in q)+' Z"/>\n'; n+=1
  i=t.index('</g>',t.index(f'<g id="{a}"')); t=t[:i]+add+t[i:]
# pillars at the data's size: a small octagon, in the wall and in the floor's hole
for (x,y),(X,Y) in {(1004,1132):(1002,1130),(1139,914):(1137,913),(1267,1004):(1265,1002)}.items():
  oct_=[(X+1,Y),(X+4,Y),(X+5,Y+1),(X+5,Y+4),(X+4,Y+5),(X+1,Y+5),(X,Y+4),(X,Y+1)]
  k=0
  def f(m):
    global k
    p=[tuple(map(int,v.split(','))) for v in re.findall(r'\d+,\d+',m[0])]
    if set(p)!={(x,y),(x+3,y),(x+3,y+3),(x,y+3)}: return m[0]
    k+=1; ar=sum(p[i-1][0]*p[i][1]-p[i][0]*p[i-1][1] for i in range(4))
    return 'M'+' L'.join(f'{u},{v}' for u,v in (oct_ if ar>0 else oct_[::-1]))+' Z'
  t=re.sub(r'M[^MZ]*Z',f,t); assert k==2,(x,y,k)
open('out/drawing.svg','w').write(t)
