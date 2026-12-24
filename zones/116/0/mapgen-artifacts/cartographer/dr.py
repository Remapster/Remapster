import re
from shapely.geometry import LineString,Polygon,box
from shapely.ops import unary_union
s=open('out/drawing.svg').read()
W=[];F=[]
for m in re.finditer(r'<path [^>]*data-layer="(walls|floor-L0)"[^>]*?d="([^"]*)"',s):
    if 'A' in m[2]: continue
    for sub in m[2].split('M')[1:]:
        c=[tuple(map(int,q)) for q in re.findall(r'(\d+),(\d+)',sub)]
        if m[1]=='walls':W.append(LineString(c+([c[0]] if 'Z' in sub else [])))
        elif len(c)>2:F.append((Polygon(c).buffer(0),'x'))
w=unary_union(W);T=open('scratch/drops.txt').read().split('beside walked floor, tallest first:')[1]
n=0;out=[]
for l in T.splitlines():
    if 'yalm down' not in l:
        if l.strip() and n: break
        continue
    n+=1; h=float(l.split()[0]); L=float(re.search(r'([\d.]+) long',l)[1]); p=[tuple(map(int,q)) for q in re.findall(r'\((\d+), (\d+)\)',l)]
    d=w.distance(LineString(p)) 
    if d>5 and (h>=1.8 or L>12): out.append((round(d),h,L,p))
print(n,len(out)); [print(o) for o in out[:70]]
