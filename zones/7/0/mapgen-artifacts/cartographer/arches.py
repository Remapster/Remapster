exec(open('scratch/gaps.py').read().split("tru=w&(s<50)")[0])
import subprocess
from PIL import Image,ImageDraw
from concurrent.futures import ThreadPoolExecutor
H=np.where(T>1.7,1,0).astype(bool)&fin
H&=~((X>1246)&(X<1380)&(Y>1022)&(Y<1183))&~((X>835)&(X<1090)&(Y<1255))
rr=int(2.6*k);yy_,xx_=np.mgrid[-rr:rr+1,-rr:rr+1];disc=yy_**2+xx_**2<=rr*rr
thin=H&~nd.binary_opening(H,disc)
lb,n=nd.label(thin);free=(T<=1.7)&fin
c=[]
opened=nd.binary_opening(H,disc);lo,_=nd.label(opened)
for i,sl in enumerate(nd.find_objects(lb),1):
    sl=tuple(slice(max(0,q.start-3),q.stop+3) for q in sl);q=lb[sl]==i
    if q.sum()<1.2*k*k: continue
    d=nd.binary_dilation(q,np.ones((3,3)))
    t,nt=nd.label(d&opened[sl])                      # it hangs between two thick parts
    if nt<2: continue
    ls,ns=nd.label(nd.binary_dilation(q,np.ones((3,3)))&free[sl],np.ones((3,3)))
    if ns<2: continue                                # free ground on both sides
    ends=[np.argwhere(t==j).mean(0) for j in range(1,nt+1)]
    v=ends[1]-ends[0];mid=(ends[0]+ends[1])/2
    pt=np.argwhere(q);mid=pt[np.argmin(((pt-mid)**2).sum(1))]
    v=v/np.hypot(*v);nrm=np.array([-v[1],v[0]]);y,x=mid+[sl[0].start,sl[1].start]
    best=None
    for sg in(1,-1):
        for r in range(10,40,3):
            a,b=int(y+sg*nrm[0]*r),int(x+sg*nrm[1]*r)
            if free[a,b] and dt_[a,b]>3 if (dt_:=globals().setdefault('DT',nd.distance_transform_edt(free))) is not None else 0:
                if best is None or r<best[0]: best=(r,a,b)
                break
    if best is None: continue
    r,a,b=best;yaw=(np.degrees(np.arctan2(x-b,-(y-a))))%360
    c.append((o[0]+x/k,o[1]+y/k,o[0]+b/k,o[1]+a/k,yaw,f[a,b]+1.9,f[y,x]))
print(len(c))
def shot(j):
    x,y,a,b,yaw,h,t=c[j];p=f'views/arch{j}.png'
    subprocess.run(['./mg','view','7/0','--at',f'{a:.0f},{b:.0f}','--yaw',f'{yaw:.0f}','--pitch','8','--height',f'{h:.1f}','--size','400x300','--fov','100','--out',p],capture_output=True)
    return p
with ThreadPoolExecutor(6) as ex: ps=list(ex.map(shot,range(len(c))))
S=Image.new('RGB',(1600,300*((len(c)+3)//4)));d=ImageDraw.Draw(S)
for j,p in enumerate(ps):
    try: S.paste(Image.open(p).convert('RGB'),(j%4*400,j//4*300))
    except Exception as e: print(j,e)
    d.rectangle((j%4*400,j//4*300,j%4*400+130,j//4*300+14),fill='white');d.text((j%4*400+3,j//4*300+1),f'{j}: {c[j][0]:.0f},{c[j][1]:.0f}',fill='red')
S.save('scratch/arches.png');print(S.size)
for j,q in enumerate(c): print(j,[round(float(v),1) for v in q])
json.dump([[float(v) for v in q] for q in c],open('scratch/arches.json','w'))
