import math,re,pathlib
R=pathlib.Path(__file__).resolve().parent.parent
s=(R/'drawing.svg').read_text()
segs=[]
for m in re.finditer(r'<path[^>]*id="((?:wall|ledge)[^"]*)"[^>]*?\sd="([^"]+)"',s):
    if m[1].startswith('ledge'): continue
    for sub in re.split(r'(?=M)',m[2]):
        n=[float(x) for x in re.findall(r'-?\d+\.?\d*',sub)]
        p=list(zip(n[::2],n[1::2]))
        if 'Z' in sub.upper() and p: p.append(p[0])
        segs+=[(a,b,m[1]) for a,b in zip(p,p[1:]) if 1150<a[0]<1300 and 1030<a[1]<1180]
def d(p,a,b):
    ax,ay=a;bx,by=b;L=(bx-ax)**2+(by-ay)**2
    t=0 if L==0 else max(0,min(1,((p[0]-ax)*(bx-ax)+(p[1]-ay)*(by-ay))/L))
    return math.hypot(p[0]-ax-t*(bx-ax),p[1]-ay-t*(by-ay))
body=[(8,26),(14.3,24.3),(27,21.7),(40,20),(53,19),(66,18.9),(79,19.7),(86,20.4)]
body=[(a[0]+(b[0]-a[0])*k/4,a[1]+(b[1]-a[1])*k/4) for a,b in zip(body,body[1:]) for k in range(4)]
head=[(104,24),(80,9.5),(76.5,30.5),(92,17),(90,27)]
def ev(cx,cy,ang,flip=False):
    # centre of the 112x40 box sits at (56,20)
    c,q=math.cos(math.radians(ang)),math.sin(math.radians(ang)); out=[]
    for grp in (body,head):
        best=(99,)
        for x,y in grp:
            u,v=x-56,(y-20)*(-1 if flip else 1)
            p=(cx+u*c-v*q,cy+u*q+v*c)
            best=min([best]+[(round(d(p,a,b),1),i,tuple(round(z) for z in p)) for a,b,i in segs])
        out.append(best)
    return out
print('segs',len(segs))
# now: use box centre 1245,1095 turned round 1233,1096
c,q=math.cos(math.radians(132)),math.sin(math.radians(132))
cx,cy=1233+12*c-(-1)*q,1096+12*q+(-1)*c
print('now',(round(cx),round(cy)),ev(cx,cy,132))
r=[]
for f in (0,1):
  for x in range(1205,1246):
    for y in range(1080,1125):
      for a in range(90,170,3):
        e=ev(x,y,a,f); r.append((min(e[0][0],e[1][0]),f,x,y,a,e))
r.sort(key=lambda t:-t[0])
for t in r[:6]: print(t)
