import re,numpy as np,json
from PIL import Image,ImageDraw
from scipy import ndimage as nd
S=20;X0,Y0,X1,Y1=1240,1016,1386,1190
W,H=(X1-X0)*S,(Y1-Y0)*S
def rings(d):
    o=[]
    for q in re.split('[M]',d)[1:]:
        v=[float(z) for z in re.findall(r'-?\d+\.?\d*',q)]; o.append([((x-X0)*S,(y-Y0)*S) for x,y in zip(v[::2],v[1::2])])
    return o
s=open('decor.svg').read(); dr=open('drawing.svg').read()
def fill(tags):
    a=np.zeros((H,W),bool)
    for t in tags:
        one=np.zeros((H,W),bool)
        for p in rings(re.search(r'\sd="([^"]+)"',t).group(1)):
            if len(p)>2:
                xs=[q[0] for q in p];ys=[q[1] for q in p]
                if max(xs)<0 or min(xs)>W or max(ys)<0 or min(ys)>H: continue
                m=Image.new('1',(W,H));ImageDraw.Draw(m).polygon(p,fill=1);one^=np.array(m)
        a|=one
    return a
P=re.findall(r'<path[^>]*>',s); g=lambda t:(re.search(r'\bid="([^"]+)"',t) or [0,''])[1]
ink=fill([t for t in P if re.match(r'cliff-\d',g(t))]); face=fill([t for t in P if g(t)=='cliff-faces'])
D=re.findall(r'<path[^>]*>',dr)
fl=fill([t for t in D if g(t).startswith('floor')]); print('floor frac',fl.mean(),'ink',ink.mean(),'face',face.mean())
wall=Image.new('1',(W,H));wd=ImageDraw.Draw(wall)
for t in D:
    if g(t).startswith('wall'):
        for p in rings(re.search(r'\sd="([^"]+)"',t).group(1)): 
            if len(p)>1: wd.line(p+([p[0]] if 'Z' in t else []),fill=1,width=50)
wall=np.array(wall)
free=fl&~ink&~face&~wall
L,n=nd.label(free); sz=nd.sum(free,L,range(1,n+1))
a=np.array(Image.open('heightmap.land.webp').crop((X0*4,Y0*4,X1*4,Y1*4))).astype(float); h=a[:,:,0]/3-42.58; h[a[:,:,3]==0]=np.nan
h20=np.kron(h,np.ones((5,5)))
at=lambda x,y:L[int((y-Y0)*S),int((x-X0)*S)]
print('plain',at(1244,1090),at(1382,1110),at(1312,1186),'top',at(1285,1090),at(1345,1090),'crack',at(1310,1100))
for k in np.argsort(-sz)[:45]:
    ys,xs=np.where(L==k+1); hv=h20[L==k+1]
    print(k+1,round(sz[k]/400,1),'x',round(xs.min()/S+X0,1),round(xs.max()/S+X0,1),'y',round(ys.min()/S+Y0,1),round(ys.max()/S+Y0,1),'h',np.nanpercentile(hv,[2,50,98]).round(1))
# cliffs in data (step>1.5 in 0.25px) crossing drawn free floor
hh=np.where(np.isnan(h),0,h); gx=nd.maximum_filter(np.where(np.isnan(h),-99,h),3)-nd.minimum_filter(np.where(np.isnan(h),99,h),3)
st=np.kron(gx>3,np.ones((5,5)))>0
bad=nd.binary_opening(st&free,iterations=3); B,m=nd.label(nd.binary_dilation(bad,iterations=6))
r=[(round((bad&(B==k+1))[o].sum()/400,2),round((o[1].start+o[1].stop)/2/S+X0),round((o[0].start+o[0].stop)/2/S+Y0)) for k,o in enumerate(nd.find_objects(B))]
print('steps>3 on plain drawn floor',sorted(r,reverse=True)[:30])
np.savez_compressed('scratch/t2.npz',L=L.astype(np.int32),free=free,ink=ink,face=face,h=h)
