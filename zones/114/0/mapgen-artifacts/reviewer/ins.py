import re
s=open('drawing.svg').read()
d=re.search(r'id="floor-1"[^>]* d="([^"]*)"',s).group(1)
P=[tuple(map(float,m)) for m in re.findall(r'(-?[\d.]+),(-?[\d.]+)',d.split('Z')[0])]
W=[]
for m in re.finditer(r'<path id="((?:wall|ledge)-\d+)"[^>]* d="([^"]*)"',s):
    q=[tuple(map(float,x)) for x in re.findall(r'(-?[\d.]+),(-?[\d.]+)',m[2])]; W+=list(zip(q,q[1:]))
def inside(x,y):
    r=False
    for (a,b),(c,e) in zip(P,P[1:]+P[:1]):
        if (b>y)!=(e>y) and x<(c-a)*(y-b)/(e-b)+a: r=not r
    return r
def dist(x,y):
    o=1e9
    for (a,b),(c,e) in W:
        l=(c-a)**2+(e-b)**2 or 1; t=max(0,min(1,((x-a)*(c-a)+(y-b)*(e-b))/l))
        o=min(o,((a+t*(c-a)-x)**2+(b+t*(e-b)-y)**2)**.5)
    return o
import subprocess,sys
o=subprocess.run([sys.executable,'measure.py','drops','-h'],capture_output=True,text=True).stdout
print(o[-900:])
n=0
for l in open('scratch/drops_all.txt'):
    m=re.search(r'([\d.]+) yalm down.*?([\d.]+) long +\(([\d.]+), ([\d.]+)\) -> \(([\d.]+), ([\d.]+)\)',l)
    if not m: continue
    h,L,a,b,c,e=map(float,m.groups()); x,y=(a+c)/2,(b+e)/2
    n+=1
    if inside(x,y) and not(765<x<840 and 1145<y<1225) and dist(x,y)>5 and L>=3: print(l.strip(),'dist',round(dist(x,y)))
print(n)
