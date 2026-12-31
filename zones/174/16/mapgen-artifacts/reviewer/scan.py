import json,re,subprocess
s=open('drawing.svg').read()
def poly(i):
    d=re.search(r'<path id="%s"[^>]* d="([^"]*)"'%i,s).group(1)
    return [[tuple(map(float,p.split(','))) for p in re.findall(r'-?[\d.]+,-?[\d.]+',r)] for r in d.split('M') if r]
P=poly('floor-1')
def ins(x,y):
    c=False
    for r in P:
        for (a,b),(e,f) in zip(r,r[1:]+r[:1]):
            if (b>y)!=(f>y) and x<(e-a)*(y-b)/(f-b)+a: c=not c
    return c
H={}
for v in range(720,1270,60):
  for u in range(640,1400,60):
    o=subprocess.run(['./mgpy','measure.py','grid',*map(str,(u,v,u+58,v+58)),'--step','2'],capture_output=True,text=True).stdout.splitlines()
    us=None
    for l in o:
        t=l.split()
        if 'v \\ u' in l: us=[int(x) for x in t[3:]]
        elif us and t and t[0].isdigit():
            for x,h in zip(us,t[1:]):
                if h!='-': H[x,int(t[0])]=float(h)
print(len(H))
hit={}
for (x,y),h in H.items():
    if not ins(x,y): continue
    for dx,dy in((1,0),(0,1),(-1,0),(0,-1)):
        for k in (2,4,6):
            q=(x+dx*k,y+dy*k)
            if q in H:
                if h-H[q]>=1.6 and ins(*q): hit.setdefault((x//16*16,y//16*16),[]).append((round(h-H[q],1),x,y,q))
                break
for k in sorted(hit): print(k,len(hit[k]),max(hit[k]))
