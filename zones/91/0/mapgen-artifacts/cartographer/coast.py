import numpy as np,heapq,json
from PIL import Image
from scipy import ndimage as nd
from shapely.geometry import LineString
im=np.asarray(Image.open('views/gamemap-64-64-1984-1984-x1.png').convert('RGB')).astype('f4')
s=nd.gaussian_filter(im,(1.5,1.5,0)); 
land=s[...,0]-s[...,2]          # land yellow, sea grey
b=nd.gaussian_filter(im[...,0]-im[...,2],3); gy,gx=np.gradient(b); e=np.hypot(gx,gy)
dark=nd.gaussian_filter(im.sum(2),8)-nd.gaussian_filter(im.sum(2),1.5)
f=np.clip(e/np.percentile(e,99),0,1)+np.clip(dark/25,0,1.2)
Image.fromarray((np.clip(f/2,0,1)*255).astype('u1')).save('scratch/coastf.png')
seg=[[(2,492),(50,475),(140,450),(190,475),(235,500),(268,540),(390,545),(525,558),(600,545),(670,525),(700,490),(730,450),(790,445),(870,430),(960,430),(1012,418)],
[(1036,418),(1095,435),(1115,452),(1160,445),(1240,432),(1290,432),(1345,445)],
[(1362,447),(1400,440),(1465,402),(1550,400),(1530,440),(1500,490),(1443,545),(1440,562)],
[(1452,574),(1490,590),(1475,650),(1480,740),(1520,860),(1510,910),(1550,960),(1585,1025),(1575,1070),(1515,1130),(1525,1210),(1450,1290),(1370,1390),(1290,1450),(1290,1505),(1320,1535),(1415,1570),(1410,1650),(1360,1700),(1290,1780),(1250,1850),(1178,1905)]]
def path(a,b_):
    c=1/(.12+f)**1.7; x0,x1=sorted((a[0],b_[0]));y0,y1=sorted((a[1],b_[1]))
    x0=max(0,x0-30);y0-=30;x1=min(1919,x1+30);y1=min(1919,y1+30)
    D={a:0};P={};q=[(0,a)]
    while q:
        dd,p=heapq.heappop(q)
        if p==b_:break
        if dd>D[p]:continue
        for dx in(-1,0,1):
            for dy in(-1,0,1):
                n=(p[0]+dx,p[1]+dy)
                if n==p or not(x0<=n[0]<=x1 and y0<=n[1]<=y1):continue
                v=dd+c[n[1],n[0]]*(1.414 if dx and dy else 1)
                if v<D.get(n,1e18):D[n]=v;P[n]=p;heapq.heappush(q,(v,n))
    r=[b_]
    while r[-1]!=a:r.append(P[r[-1]])
    return r[::-1]
def snap(p,r=9):
    y0=p[1]-r;x0=max(0,p[0]-r); w=f[y0:p[1]+r+1,x0:p[0]+r+1]; i=np.unravel_index(w.argmax(),w.shape); return (x0+int(i[1]),y0+int(i[0]))
out=[]
for s_ in seg:
    w=[s_[0]]+[snap(p) for p in s_[1:-1]]+[s_[-1]]; L=[w[0]]
    for a,b_ in zip(w,w[1:]):L+=path(a,b_)[1:]
    out.append([(int(round(x+64)),int(round(y+64))) for x,y in LineString(L).simplify(1.6).coords])
print([len(o) for o in out]); json.dump(out,open('scratch/coast.json','w'))
