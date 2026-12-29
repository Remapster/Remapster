import re,math
from shapely.geometry import LineString,Point,box
from shapely.ops import unary_union
s=open('drawing.svg').read()
W=[]
for m in re.finditer(r'<path [^>]*>',s):
    t=m.group(0)
    if 'data-layer="walls"' not in t: continue
    i=re.search(r'id="([^"]*)"',t)[1]; d=re.search(r' d="([^"]*)"',t)[1]
    for sub in d.split('M')[1:]:
        p=[tuple(map(float,q.split(','))) for q in re.findall(r'[-\d.]+,[-\d.]+',sub)]
        if 'Z' in sub:p.append(p[0])
        if len(p)>1:W.append((i,'trail' in t,LineString(p)))
solid=[(i,l) for i,t,l in W if not t]
def n(line): return sum(0 if (g:=l.intersection(line)).is_empty else len(getattr(g,'geoms',[g])) for i,l in solid)
o=(1199,1026)
res=[]
for a in range(0,360,3):
    for R in range(60,420,10):
        e=(o[0]+R*math.cos(math.radians(a)),o[1]+R*math.sin(math.radians(a)))
        # room for text box w x h centred beyond the end
        for w,h in((330,46),(176,92)):
            c=math.cos(math.radians(a));q=math.sin(math.radians(a))
            k=min(w/2/abs(c) if abs(c)>1e-6 else 1e9,h/2/abs(q) if abs(q)>1e-6 else 1e9)+8
            x=e[0]+k*c;y=e[1]+k*q
            b=box(x-w/2-4,y-h/2-4,x+w/2+4,y+h/2+4)
            if all(not l.intersects(b) for _,_,l in W): res.append((n(LineString([o,e])),R,a,w,round(x),round(y)))
res.sort();seen=set()
for r in res:
    if (r[2]//15,r[3]) in seen: continue
    seen.add((r[2]//15,r[3]));print(r)
    if len(seen)>18:break
