import re,math,sys
from shapely.geometry import LineString,Polygon,Point
from shapely.ops import unary_union
from shapely import affinity as A
d=open('drawing.svg').read(); W=[];L={}
for m in re.finditer(r'<path id="([^"]+)" class="rm-s-wall" data-layer="walls"[^>]* d="([^"]+)"',d):
    n=[tuple(map(float,q)) for q in re.findall(r'([\d.]+),([\d.]+)',m[2])]
    if 'Z' in m[2]: n.append(n[0])
    if m[1].startswith('ledge'): L[m[1]]=LineString(n)
    else: W.append(LineString(n))
walls=unary_union(W)
sh=Polygon([(27.7,19.6),(34.2,19.3),(40.6,19.2),(47.1,19.3),(53.5,19.6),(60,20.1),(60,24.7),(53.5,23.8),(47.1,23.1),(40.6,22.6),(34.2,22.3),(27.7,22.2)])
hd=Polygon([(78,25.9),(54,11.4),(56.3,14.9),(57.2,18),(57,21.4),(54.5,25.9),(50.5,32.4)])
mid=LineString([(27.7,20.9),(40.6,20.9),(53.5,21.7),(78,25.9)])
ar=unary_union([sh,hd])
def pl(g,x,y,k,a):
    g=A.translate(g,-44,-21); g=A.scale(g,k,k,origin=(0,0)); g=A.rotate(g,a,origin=(0,0)); return A.translate(g,x,y)
s=open('out/decor.svg').read(); new=s
for m in re.finditer(r'<use id="(one-way-\w+)"[^>]*x="([\d.]+)" y="([\d.]+)" width="([\d.]+)"[^>]*?(?:transform="rotate\(([-\d.]+)[^"]*")?/>',s):
    i=m[1];k0=float(m[4])/112;x0=float(m[2])+44*k0;y0=float(m[3])+21*k0;a0=float(m[5] or 0)
    g=pl(ar,x0,y0,k0,a0); led=min(L.values(),key=lambda l:l.distance(Point(x0,y0)))
    c0=g.distance(walls)-1.5
    best=None
    if c0<2:
      for ki in range(int(k0*100+.5),29,-1):
        k=ki/100
        for dx in range(-6,7):
          for dy in range(-5,6):
            for da in (-12,-8,-4,0,4,8,12):
              x,y,a=x0+dx*.8,y0+dy*.8,a0+da
              md=pl(mid,x,y,k,a); cr=md.intersection(led)
              if cr.is_empty or cr.geom_type!='Point': continue
              f=md.project(cr)/md.length
              if not .2<f<.55: continue
              h=pl(hd,x,y,k,a)
              if h.distance(led)<1.5: continue
              c=pl(ar,x,y,k,a).distance(walls)-1.5
              if c<2: continue
              cost=abs(dx)+abs(dy)+abs(da)/3-c
              if best is None or cost<best[0]: best=(cost,x,y,k,a,c)
        if best: break
    print(i,'k',round(k0,2),'free',round(c0,1),'->',best and [round(v,2) for v in best[1:]])
    if best:
        _,x,y,k,a,c=best
        new=new.replace(m[0],f'<use id="{i}" href="#rm-one-way" data-layer="decorations" x="{x-44*k:.2f}" y="{y-21*k:.2f}" width="{112*k:.2f}" height="{40*k:.2f}" transform="rotate({a:g} {x:.2f} {y:.2f})"/>')
if '--write' in sys.argv: open('out/decor.svg','w').write(new)
