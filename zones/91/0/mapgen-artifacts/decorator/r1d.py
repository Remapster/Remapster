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


R0=open('scratch/decor.r0.svg').read()
S9=lambda x,y:Polygon([(x+a*29/32,y+b*50/56) for a,b in SH['conifer']])
T=('tree.11','tree.19','tree.21','tree.33');done={}
for i in T:
    m=re.search(r'<use id="%s"[^>]* x="(\d+)" y="(\d+)"'%re.escape(i),R0);x,y=int(m[1])+2,int(m[2])+5
    oth=unary_union([sh(*v) for j,v in U.items() if j not in T]+list(done.values()));best=None
    for lim,ov,R in ((4.5,5,12),(4,12,20),(3.5,20,24),(3.5,40,28)):
        for dx in range(-R,R+1):
            for dy in range(-R,R+1):
                q=S9(x+dx,y+dy)
                if not q.within(floor) or q.distance(walls)<lim or q.intersection(band).area>ov or q.distance(oth)<1: continue
                if best is None or dx*dx+dy*dy<best[0]: best=(dx*dx+dy*dy,dx,dy)
        if best: break
    print(i,best,lim,ov)
    pat=r' *<use id="%s"[^>]*/>\n'%re.escape(i)
    if best:
        done[i]=S9(x+best[1],y+best[2])
        s=re.sub(r'(<use id="%s"[^>]*) x="\d+" y="\d+" width="\d+" height="\d+"'%re.escape(i),lambda m:m.group(1)+' x="%d" y="%d" width="29" height="50"'%(x+best[1],y+best[2]),s)
    else: s=re.sub(pat,'',s)
open('out/decor.svg','w').write(s)
