import re
N=[(.01,.98),(.19,.44),(.27,.58),(.47,.11),(.62,.52),(.76,.31),(.98,.98)]
M=[(1130,1020,120,80,0),(1194,1073,127,85,0),(1308,1082,120,80,1),(1260,1223,125,83,0)]
polys=[[(x+w*((1-a) if f else a),y+h*b) for a,b in N] for x,y,w,h,f in M]
def inside(p,P):
    r=False;j=len(P)-1
    for i in range(len(P)):
        a,b=P[i],P[j]
        if (a[1]>p[1])!=(b[1]>p[1]) and p[0]<(b[0]-a[0])*(p[1]-a[1])/(b[1]-a[1])+a[0]: r=not r
        j=i
    return r
L=[(1082,1394,1308,1461),(1084,969,1346,1013),(1256,1171,1416,1215),(1062,1280,1234,1343),(1056,1353,1289,1381)]
def ov(a,b): return max(0,min(a[2],b[2])-max(a[0],b[0])),max(0,min(a[3],b[3])-max(a[1],b[1]))
W={}
for i,d in re.findall(r'id="(thicket-[^"]+)"[^>]* d="([^"]+)"',open('out/decor.svg').read()):
    p=[tuple(map(float,q.split(','))) for q in re.findall(r'[\d.]+,[\d.]+',d)]
    W[i]=(min(x for x,y in p),min(y for x,y in p),max(x for x,y in p),max(y for x,y in p))
B=[]
for q in re.findall(r'href="#rm-wood-bush[^>]* x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"',open(__import__('sys').argv[1] if len(__import__('sys').argv)>1 else 'preview/map.svg').read()):
    x,y,w,h=[4*float(v) for v in q]; B.append((x,y,x+w,y+h))
bad=[]
for i,b in W.items():
    f=max([ov(b,c)[0]*ov(b,c)[1]/((c[2]-c[0])*(c[3]-c[1])) for c in B]+[0])
    if f<.38 and i not in ('thicket-m-13','thicket-m-16','thicket-m-17'): bad.append('%s %.2f'%(i,f))
for c in B:
    # bush silhouette: an ellipse in its box
    pts=[(u/20,v/20) for u in range(1,20) for v in range(1,20) if (u/20-.5)**2+(v/20-.5)**2<.25]
    for k,P in enumerate(polys):
        n=sum(inside((c[0]+u*(c[2]-c[0]),c[1]+v*(c[3]-c[1])),P) for u,v in pts)/len(pts)
        if n>.03: bad.append('mtn%d (%d,%d) %.2f'%(k+1,c[0],c[1],n))
    for l in L:
        o=ov(c,l)
        if min(o)>5: bad.append('label (%d,%d) %d'%(c[0],c[1],min(o)))
print(len(bad),len(B),bad)
