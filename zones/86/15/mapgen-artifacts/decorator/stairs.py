import re,subprocess
d=open('drawing.svg').read()
pts=[tuple(map(float,p.split(','))) for p in re.findall(r'[\d.]+,[\d.]+',re.search(r'id="floor-1".*? d="([^"]+)"',d).group(1))]
seg=list(zip(pts,pts[1:]+pts[:1]))
def ext(a,b):
    dx,dy=b[0]-a[0],b[1]-a[1];lo,hi=-9,9;mid=.5
    for p,q in seg:
        ex,ey=q[0]-p[0],q[1]-p[1];D=dx*ey-dy*ex
        if abs(D)<1e-9:continue
        t=((p[0]-a[0])*ey-(p[1]-a[1])*ex)/D;u=((p[0]-a[0])*dy-(p[1]-a[1])*dx)/D
        if 0<=u<=1:
            if t<mid:lo=max(lo,t)
            else:hi=min(hi,t)
    L=(dx*dx+dy*dy)**.5
    lo+=2/L;hi-=2/L
    return [round(v) for t in(lo,hi) for v in(a[0]+t*dx,a[1]+t*dy)]
F={'southwest':[(969,1108,973,1125),(974,1108,978,1123),(979,1106,984,1122),(983,1104,989,1120),(987,1103,994,1120)],
'hall':[(1118,988,1125,1005),(1124,987,1130,1003),(1129,987,1134,1002),(1134,986,1137,1002),(1140,986,1142,1002)],
'north':[(1047,906,1061,908),(1047,911,1061,914),(1046,916,1062,921),(1045,920,1063,927)],
'northwest':[(1163,858,1162,872),(1168,858,1166,873),(1174,861,1171,874),(1179,862,1175,875),(1184,864,1179,877)],
'east':[(1253,914,1248,930),(1258,917,1254,931),(1263,918,1259,932),(1267,919,1264,933),(1271,919,1269,933)],
'south':[(1178,928,1197,935),(1179,933,1195,939),(1179,938,1194,943),(1179,943,1193,946),(1179,948,1193,950)]}
for n,T in F.items():
    for i,t in enumerate(T,1):
        x1,y1,x2,y2=ext(t[:2],t[2:]);print(n,i,x1,y1,x2,y2)
        subprocess.run(['./mgpy','svgq.py','add','everbloom-hollow',f'<path id="stair-{n}-{i}" data-layer="stairs" class="rm-s-stair" d="M{x1},{y1} L{x2},{y2}"/>'],check=True,capture_output=True)
