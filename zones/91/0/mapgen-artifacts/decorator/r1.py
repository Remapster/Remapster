import re
from shapely.geometry import *
from shapely.ops import unary_union
dr=open('drawing.svg').read();lines=[];floor=Polygon()
for t in re.findall(r'<path[^>]*>',dr):
    dd=re.search(r'\sd="([^"]+)"',t)
    if not dd: continue
    for sub in dd.group(1).split('M')[1:]:
        p=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+)[ ,](-?[\d.]+)',sub)]
        if 'id="floor-1"' in t: floor=floor.symmetric_difference(Polygon(p).buffer(0)) if len(p)>2 else floor
        elif 'class="rm-f' not in t and len(p)>1: lines.append(LineString(p+p[:1] if 'Z' in sub else p))
walls=unary_union(lines)
s=open('out/decor.svg').read()
bp=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',re.search(r'id="trail.band"[^>]*d="([^"]+)"',s).group(1).split('M')[1])]
band=Polygon(bp).buffer(0)
SH={'conifer':[(16,2),(24,21),(30.4,41),(24,43.5),(17.4,44.5),(17.4,54.5),(14.6,54.5),(14.6,44.5),(8,43.5),(1.6,41),(8,21)],'mountain':[(2,78),(24,36),(32,46),(58,8),(80,40),(92,24),(118,78)],'hill':[(3,32),(17.6,3),(33,31)]}
U={m.group(1):[m.group(2),int(m.group(3)),int(m.group(4))] for m in re.finditer(r'<use id="([^"]+)"[^>]*href="#rm-(\w+)" x="(\d+)" y="(\d+)"',s)}
sh=lambda k,x,y:Polygon([(x+a,y+b) for a,b in SH[k]])
for i,(k,x,y) in U.items():
    need=5 if k=='conifer' else 4
    g=sh(k,x,y);d0=g.distance(walls)
    if d0>=need: continue
    oth=unary_union([sh(*v) for j,v in U.items() if j!=i]);best=None
    for lim in (need,5) if need>5 else (need,):
      for dx in range(-32,33):
        for dy in range(-32,33):
            q=sh(k,x+dx,y+dy)
            if k=='conifer' and (not q.within(floor) or q.intersects(band)): continue
            if k!='conifer' and q.intersects(floor): continue
            if q.distance(walls)<lim or q.distance(oth)<2: continue
            r=dx*dx+dy*dy
            if best is None or r<best[0]: best=(r,dx,dy)
      if best: break
    print(i,k,'clear %.1f'%d0,'->',best)
    if best:
        U[i]=[k,x+best[1],y+best[2]]
        s=re.sub(r'(<use id="%s"[^>]*) x="\d+" y="\d+"'%re.escape(i),lambda m:m.group(1)+' x="%d" y="%d"'%(U[i][1],U[i][2]),s)
s2=re.search(r'<path id="coast".*?/>',s).group(0);print(s2[-0:][:0],[m for m in re.findall(r'M[^M"]*',s2) ] and [ (m[:20],m[-12:]) for m in re.findall(r'M\d[^M"]*',s2)])
n=s2.replace('L1410,510','L1410,510 L1413,512') if 'L1410,510' in s2 else s2
n=n.replace('M1450,509','M1423,512 L1450,509');assert n.count('1413,512')==1 and n.count('M1423,512')==1
s=s.replace(s2,n);open('out/decor.svg','w').write(s)
