import re,math,sys
sys.path.insert(0,'scratch')
from fit import dist
s=open('out/decor.svg').read()
def smooth(p):
    n=len(p); d=f"M{p[0][0]},{p[0][1]}"
    for i in range(n):
        a,b,c,e=p[i-1],p[i],p[(i+1)%n],p[(i+2)%n]
        d+=f" C{b[0]+(c[0]-a[0])/6:.1f},{b[1]+(c[1]-a[1])/6:.1f} {c[0]-(e[0]-b[0])/6:.1f},{c[1]-(e[1]-b[1])/6:.1f} {c[0]},{c[1]}"
    return d+" Z"
def shape(k,x,y,cap,N=12):
    p=[]
    for i in range(N):
        t=2*math.pi*i/N; q=0; lim=cap(t)
        while q<lim and dist(x+q*math.cos(t),y+q*math.sin(t))>=4.5: q+=.1
        p.append((round(x+q*math.cos(t)),round(y+q*math.sin(t))))
    xs=[a[0] for a in p]; ys=[a[1] for a in p]
    print(k,min(xs),max(xs),min(ys),max(ys))
    cx,cy=round((min(xs)+max(xs))/2),round((min(ys)+max(ys))/2)
    global s
    s=re.sub(rf'(id="big-tree-{k}"[^>]* d=")[^"]+',lambda m:m[1]+smooth(p),s)
    s=re.sub(rf'<circle id="big-tree-{k}-heart"[^>]*/>',f'<circle id="big-tree-{k}-heart" data-layer="landmarks" class="rm-f-ink_deco" cx="{cx}" cy="{cy}" r="{2 if "hall" in k else 3}"/>',s)
for k,x,y in [("nw",986,1035),("n",1050,1098),("ne",1177,1099),("sw",986,1226),("se",1195,1286)]: shape(k,x,y,lambda t:11.5)
for k,x,y in [("sw-hall",963,1300),("north-hall",1017,1125),("south-hall",1078,1317)]: shape(k,x,y,lambda t:7)
p=[(1199,1192),(1202,1189),(1206,1187),(1210,1190),(1210,1195),(1207,1198),(1203,1196)]
print([round(dist(*q),1) for q in p])
s=re.sub(r'(id="big-tree-east-hall"[^>]* d=")[^"]+',lambda m:m[1]+smooth(p),s)
s=re.sub(r'(id="big-tree-east-hall-heart"[^>]*) cx="[^"]*" cy="[^"]*"',r'\1 cx="1205" cy="1192"',s)
L="M1118,1333 C1115,1338 1118,1342 1116,1347 C1115,1351 1117,1355 1114,1360"
R="M1122,1333 C1124,1338 1122,1342 1123,1347 C1124,1352 1122,1355 1125,1360"
T1="M1117,1339 C1118,1343 1122,1343 1123,1348"
T2="M1116,1348 C1117,1353 1121,1354 1120,1360"
fill="M1118,1333 C1115,1338 1118,1342 1116,1347 C1115,1351 1117,1355 1114,1360 L1125,1360 C1122,1355 1124,1352 1123,1347 C1122,1342 1124,1338 1122,1333 Z"
s=re.sub(r'<path id="root-barrier[^>]*/>\n','',s)
new=f'<path id="root-barrier" data-layer="landmarks" class="rm-f-paper" d="{fill}"/>\n'+''.join(f'<path id="root-barrier-{i}" data-layer="landmarks" class="rm-s-decoration" d="{d}"/>\n' for i,d in(("a",L),("b",R),("c",T1),("d",T2)))
i=s.index('</g>'); s=s[:i]+new+s[i:]
open('out/decor.svg','w').write(s)
