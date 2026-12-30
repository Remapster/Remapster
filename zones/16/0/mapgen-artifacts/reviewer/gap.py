import re,numpy as np
from PIL import Image,ImageDraw
from collections import deque
S=4;X0,Y0,X1,Y1=640,950,1190,1415
t=open('drawing.svg').read()
P=[]
for m in re.finditer(r'<path id="(wall-[^"]+)"[^>]*? d="([^"]+)"',t):
    if 'pit' in m[1]: continue
    pts=[tuple(map(float,q.split(','))) for q in re.findall(r'[-\d.]+,[-\d.]+',m[2])]
    if 'Z' in m[2]: pts.append(pts[0])
    P.append((m[1],pts))
def comps(half,skip=()):
    im=Image.new('L',((X1-X0)*S,(Y1-Y0)*S),0);d=ImageDraw.Draw(im);r=half*S
    for i,p in P:
        if i in skip: continue
        q=[((x-X0)*S,(y-Y0)*S) for x,y in p]
        d.line(q,fill=1,width=int(2*r))
        for x,y in q: d.ellipse((x-r,y-r,x+r,y+r),fill=1)
    a=np.array(im)
    names={'NW lobe':(768,1000),'SW end E-9':(680,1110),'west F-9':(770,1190),'south G-11':(895,1370),'NE G-8':(960,1050),'east I-9':(1140,1115),'gate H-10':(1056,1262),'yard well':(888,1112),'SE H-10':(950,1290)}
    lab={}
    for n,(x,y) in names.items():
        s=(int((y-Y0)*S),int((x-X0)*S))
        if n in lab: continue
        seen=np.zeros(a.shape,bool);dq=deque([s]);seen[s]=1
        while dq:
            r0,c0=dq.popleft()
            for dr,dc in((1,0),(-1,0),(0,1),(0,-1)):
                rr,cc=r0+dr,c0+dc
                if 0<=rr<a.shape[0] and 0<=cc<a.shape[1] and not seen[rr,cc] and not a[rr,cc]: seen[rr,cc]=1;dq.append((rr,cc))
        g=[k for k,(u,v) in names.items() if seen[int((v-Y0)*S),int((u-X0)*S)]]
        for k in g: lab[k]=tuple(g)
        lab.setdefault(n,(n,))
    return sorted(set(lab.values()))
for h in (1.5,2,2.5,2.9,3.2,4): print(h,comps(h))
print('without 64,65',comps(4,('wall-64','wall-65')))
