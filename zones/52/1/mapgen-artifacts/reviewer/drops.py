import json,re,subprocess,sys
s=open('drawing.svg').read()
P={}
for m in re.finditer(r'<path id="(floor-(?:1|2|3))"[^>]* d="([^"]+)"',s):
    subs=[]
    for part in m[2].split('M')[1:]:
        subs.append([tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',part)])
    P[m[1]]=subs
def ins(x,y,subs):
    c=False
    for q in subs:
        for (a,b),(d,e) in zip(q,q[1:]+q[:1]):
            if (b>y)!=(e>y) and x<(d-a)*(y-b)/(e-b)+a: c=not c
    return c
segs=[]
for m in re.finditer(r'<path id="(?:wall|ledge)-[^>]* d="([^"]+)"',s):
    q=[tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',m[1])]
    segs+=list(zip(q,q[1:]))
def dist(x,y):
    b=1e9
    for (a,c),(d,e) in segs:
        dx,dy=d-a,e-c;l=dx*dx+dy*dy
        t=max(0,min(1,((x-a)*dx+(y-c)*dy)/l)) if l else 0
        b=min(b,((x-a-t*dx)**2+(y-c-t*dy)**2)**.5)
    return b
for l in open('scratch/drops.txt'):
    m=re.search(r'([\d.]+) yalm down.*?([\d.]+) long\s+\((\d+), (\d+)\) -> \((\d+), (\d+)\)\s+ground',l)
    if not m: continue
    d,L=float(m[1]),float(m[2]); x=(int(m[3])+int(m[5]))/2; y=(int(m[4])+int(m[6]))/2
    if d<1.5 or L<3: continue
    for k,v in P.items():
        if ins(x,y,v) and dist(x,y)>5: print(k,round(dist(x,y),1),l.strip())
