src=open('scratch/fit.py').read().split('import sys')[0]
exec(src)
from shapely.affinity import scale
L=led['ledge-1'];oth=unary_union([v for v in led.values() if v is not L]);r=[]
for x in range(622,636):
  for y in range(920,935):
    for t in range(-30,20):
      g=scale(curve(x,y,t),-1,1,origin=(x,y)); c=g.intersection(L)
      if c.is_empty: continue
      f=g.project(c if c.geom_type=='Point' else c.geoms[0])/g.length
      if .2<f<.6 and g.distance(oth)>3:
        e=[Point(g.coords[q]).distance(walls) for q in(0,-1)]
        r.append((round(min(g.distance(walls),5)*2+min(min(e),6),2),x,y,t,round(f,2),g.coords[0],g.coords[-1],round(g.distance(walls),1)))
print(sorted(r)[-4:])
