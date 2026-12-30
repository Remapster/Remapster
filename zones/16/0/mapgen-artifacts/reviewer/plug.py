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
    names={'NW lobe':(768,1000),'SW end E-9':(700,1130),'west F-9':(770,1190),'south G-11':(895,1370),'NE G-8':(960,1050),'east I-9':(1140,1115),'gate H-10':(1056,1262),'yard well':(888,1112),'SE H-10':(950,1290)}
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
base=list(P)
def t(name,plugs,h=1.5):
    P[:]=base+[("plug%d"%i,list(p)) for i,p in enumerate(plugs)]
    print(name,comps(h)); P[:]=base
A=((943,1298),(946,1304)); B=((946,1314),(944,1318)); C=((944,1327),(944,1336)); Y=((872,1080),(872,1086)); W=((855,1154),(862,1156)); F5=((834,1070),(832,1083))
D=((936,1300),(936,1307))
t('A south pit-105',[A]); t('B 105-97',[B]); t('A+B',[A,B]); t('A+B+C',[A,B,C])
t('cross',[Y]); t('W',[W]); t('F5',[F5]); t('F5+A+B',[F5,A,B]); t('A+B+W',[A,B,W]);t('A+B+cross',[A,B,Y])
t('942,1093',[((939,1090),(942,1096))]); t('942,1118',[((942,1114),(942,1122))])
