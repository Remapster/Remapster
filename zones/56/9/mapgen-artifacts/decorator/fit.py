import re,math
from shapely.geometry import LineString,Polygon,Point
from shapely.ops import unary_union
from shapely.affinity import affine_transform
t=open('drawing.svg').read(); W={}
for m in re.finditer(r'<path id="(wall-[^"]+)"[^>]*? d="([^"]+)"',t):
    p=[tuple(map(float,a.split(','))) for a in re.findall(r'[\d.]+,[\d.]+',m[2])]
    if m[2].strip().endswith('Z'): p.append(p[0])
    if len(p)>1: W[m[1]]=LineString(p)
pools=unary_union([Polygon([tuple(map(float,a.split(','))) for a in re.findall(r'\d+,\d+',m[1])]).buffer(0) for m in re.finditer(r'id="water[^>]*? d="([^"]+)"',open('out/decor.svg').read())])
shaft=[(8,26),(20.4,22.9),(33,20.7),(46.5,19.3),(59.5,18.8),(72.8,19.2),(86,20.4)]
head=[(104,24),(80,9.5),(83,19.5),(76.5,30.5)]
def place(g,x,y,a):
    c,s=math.cos(math.radians(a)),math.sin(math.radians(a))
    return affine_transform(g,[c,-s,s,c,x-44*c+21*s,y-44*s-21*c])
def both(x,y,a): return place(LineString(shaft),x,y,a),place(Polygon(head),x,y,a)
def run(edges,others):
  oth=unary_union([g for o in others for g in both(*o)]) if others else None
  R=[]
  for e in edges:
    L=W[e]
    for k in range(0,int(L.length)+1,2):
      p=L.interpolate(k)
      for a in range(0,360,5):
        x,y=round(p.x),round(p.y); s,h=both(x,y,a)
        cross=[n for n,l in W.items() if l.intersects(s) or l.intersects(h)]
        full=s.union(h)
        hd=min(l.distance(h) for l in W.values())
        tail=Point(s.coords[0]); td=min(l.distance(tail) for l in W.values())
        od=full.distance(oth) if oth else 99
        wet=h.intersection(pools).area
        n=sum(1 if l.intersection(s).geom_type=='Point' else 9 for l in W.values() if l.intersects(s))
        R.append((n,wet,hd,td,od,x,y,a,cross,e))
  return R
if __name__=='__main__':
  east=(910,1118,185); south=(888,1191,-6)
  for name,ed,oth in(('west',['wall-33'],[east,south]),('west-southside',['wall-32'],[east,south]),('NE',['wall-34','wall-35'],[east,south]),('NE without east',['wall-34','wall-35'],[south]),('east',['wall-36','wall-37'],[south])):
    print(name)
    r=[q for q in run(ed,oth) if q[0]==1 and q[1]==0 and q[2]>1 and q[3]>2 and q[4]>3]
    for q in sorted(r,key=lambda q:-min(q[2],q[3]*1.5,q[4]))[:9]: print(' head %.1f tail %.1f arrow %.1f at %d,%d,%d %s'%(q[2],q[3],q[4],*q[5:8],q[8]))
