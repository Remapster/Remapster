from ws import *
from ways import LAND
import json
from shapely.geometry import shape
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import spsolve
import time
H,Wd=ok.shape[0]//2,ok.shape[1]//2
def red(a,f): return f(f(a.reshape(H,2,Wd,2),3),1)
S0=np.load('scratch/s.npy'); s1=S0.reshape(H,4,Wd,4).max((1,3)); s1=np.where(red(ok,np.min),s1,0)
o1=red(ok,np.mean)>=.5; T1=red(T,np.mean); r1=red(rt,np.max); G1=red(G,np.max); dG1=red(dG,np.min); dR1=red(dR,np.min)
bk=np.clip((s1-.45)/.45,0,1)
land=(dG1>9)&(dR1>20)&(T1>.25)
yy,xx=np.mgrid[0:H,0:Wd]
for x,y in LAND: land|=np.hypot(xx-(x-X0),yy-(y-Y0))<5
land&=~nd.binary_dilation(r1,iterations=3)&o1
pc=[shape(f['geometry']) for f in json.load(open('walkable.geojson'))['features'] if f['properties']['piece']==6][0]
seed=r1&o1
c=np.exp(-(bk*7+T1*1.2)); c[~o1]=0
idx=np.cumsum(o1.ravel()).reshape(o1.shape)-1; N=o1.sum()
r=[];q=[];v=[]
for dy,dx in ((0,1),(1,0)):
    a=np.s_[:H-dy,:Wd-dx]; b=np.s_[dy:,dx:]; m=o1[a]&o1[b]
    w=np.sqrt(c[a]*c[b])[m]; r+=[idx[a][m]]; q+=[idx[b][m]]; v+=[w]
r=np.concatenate(r);q=np.concatenate(q);v=np.concatenate(v)
A=coo_matrix((v,(r,q)),shape=(N,N)); A=(A+A.T).tocsr(); vd=sum(np.roll(~o1,k,a) for k,a in ((1,0),(-1,0),(1,1),(-1,1)))*(dR1>4)*~((xx+X0>1200)&(yy+Y0>1600))
L=diags(np.asarray(A.sum(1)).ravel()+1e-9+.02*vd[o1])-A
fx=(seed|land)[o1]; val=seed[o1].astype(float); fr=~fx
t=time.time(); x=val.copy(); x[fr]=spsolve(L[fr][:,fr].tocsc(),-L[fr][:,fx]@val[fx]); print('solve',time.time()-t)
u=np.zeros(o1.shape); u[o1]=x; np.save('scratch/u.npy',u)
way=u>.5
lab,n=nd.label(way); way=np.isin(lab,np.unique(lab[seed]))&way
inv,n=nd.label(~way); sz=np.bincount(inv.ravel())
for i in range(1,n+1):
    if sz[i]<650:
        way[inv==i]=1
np.save('scratch/way1.npy',way)
im=np.zeros((H,Wd,3),np.uint8)+30; v=(T1*110+50).astype(np.uint8); im[...,1]=v; im[...,0]=v//2; im[...,2]=v//2; im[~o1]=(30,30,40)
im[way]=im[way]//2+np.array([130,100,30],np.uint8)
im=np.repeat(np.repeat(im,2,0),2,1); im[(s>.8)&ok]=(255,40,40); im[rt]=(255,255,255)
im=Image.fromarray(im); dr=ImageDraw.Draw(im)
for p in LAND: dr.ellipse(((p[0]-X0)*2-3,(p[1]-Y0)*2-3,(p[0]-X0)*2+3,(p[1]-Y0)*2+3),fill=(60,60,255))
for x in range(350,1760,50): [dr.text(((x-X0)*2+1,y),str(x),fill=(0,255,255)) for y in (2,700,1400,2100)]; dr.line([((x-X0)*2,0),((x-X0)*2,2816)],fill=(60,60,130))
for y in range(500,1888,50): [dr.text((x,(y-Y0)*2),str(y),fill=(0,255,255)) for x in (2,700,1400,2100)]; dr.line([(0,(y-Y0)*2),(2880,(y-Y0)*2)],fill=(60,60,130))
im.crop((0,0,1440,1440)).save('scratch/w_NW.png'); im.crop((1280,400,2780,1560)).save('scratch/w_NE.png'); im.crop((150,1240,1450,2660)).save('scratch/w_SW.png'); im.crop((1080,1160,2240,2650)).save('scratch/w_SE.png')
