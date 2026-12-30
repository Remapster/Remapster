# stencils (tight box) against walls/ledges, trail and ramps
import re
from shapely.geometry import LineString, Polygon, box, Point
def pts(d): return [tuple(map(float,p)) for p in re.findall(r'(-?[\d.]+),(-?[\d.]+)',d)]
dr=open('drawing.svg').read(); de=open('out/decor.svg').read()
walls={}
for m in re.finditer(r'<path [^>]*>',dr):
    s=m.group(0)
    if 'data-layer="walls"' in s:
        i=re.search(r'id="([^"]+)"',s)[1]
        for sub in re.search(r' d="([^"]+)"',s)[1].split('M'):
            p=pts(sub)
            if len(p)>1: walls.setdefault(i,[]).append(LineString(p))
trail=[]
for i in ('trail-1','trail-2'):
    d=re.search(r'id="%s"[^>]* d="([^"]+)"'%i,de)[1]
    trail+= [Polygon(pts(s)).buffer(0) for s in d.split('M') if len(pts(s))>2]
ramps=[(784,1172),(948,1168),(1012,1200),(1040,1235)]
for m in re.finditer(r'<use [^>]*>',de):
    s=m.group(0); g=lambda k: float(re.search(r' %s="([^"]+)"'%k,s)[1])
    i=re.search(r'id="([^"]+)"',s)[1]
    x,y,w,h=g('x'),g('y'),g('width'),g('height')
    b=Polygon([(x+w/2,y),(x+w,y+h*.85),(x+w/2,y+h),(x,y+h*.85)]) if 'conifer' in s else box(x,y,x+w,y+h)
    hit=[k for k,ls in walls.items() if any(l.intersects(b) for l in ls)]
    t=sum(p.intersection(b).area for p in trail)
    r=[p for p in ramps if b.distance(Point(p))<10]
    if hit or t>1 or r: print(i,round(x+w/2),round(y+h),hit,'trail %.0f'%t if t>1 else '','RAMP %s'%r if r else '')
