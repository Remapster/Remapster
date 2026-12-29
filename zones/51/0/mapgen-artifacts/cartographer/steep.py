import sys; sys.path[:0]=['.','scratch']
import numpy as np, json, measure, shapely
from PIL import Image, ImageDraw
from scipy import ndimage as nd
from shapely.geometry import LineString, shape
from ext import thin, lines, X0, Y0
sl=np.load('scratch/slope.npy'); h=np.load('scratch/h.npy'); ok=np.isfinite(sl)
r=measure.heights('land',320,250,1760,1840)[0]; f=np.isfinite(r); R=np.where(f,r,0)
w=nd.gaussian_filter(f.astype(float),1.2); g=nd.gaussian_filter(R,1.2)/np.maximum(w,1e-6)
gy,gx=np.gradient(g); rs=np.hypot(gx,gy)*3.2; rs[~f]=0
rs=rs.reshape(1590,4,1440,4).mean((1,3))
rs=nd.maximum_filter(rs,3)
s=np.nan_to_num(sl)
lo=(s>0.68); lab,n=nd.label(lo,np.ones((3,3))); good=np.unique(lab[s>0.95]); m=np.isin(lab,good[good>0]); m=nd.binary_closing(m)
sk=thin(m)
L=[l for l in lines(sk) if len(l)>1]
ml=shapely.line_merge(shapely.MultiLineString(L)); out=[]
for gm in getattr(ml,'geoms',[ml]):
    p=[(int(x),int(y)) for x,y in gm.coords]
    st=np.array([rs[y-Y0,x-X0]>1.12 for x,y in p])
    # height drop across: max-min in 9 px window
    runs=[];i=0
    while i<len(st):
        if st[i]:
            j=i
            while j+1<len(st) and st[j+1]: j+=1
            runs.append([i,j]); i=j+1
        else: i+=1
    mer=[]
    for a in runs:
        if mer and a[0]-mer[-1][1]<=22: mer[-1][1]=a[1]
        else: mer.append(a)
    for a,b in mer:
        n=b-a; share=st[a:b+1].mean()
        if n<16 or share<0.35: continue
        if a<=9: a=0
        if len(p)-1-b<=9: b=len(p)-1
        out.append([(round(x),round(y)) for x,y in LineString(p[a:b+1]).simplify(1.4).coords])
json.dump(out,open('scratch/steep.json','w')); print(len(out),sum(LineString(l).length for l in out))
base=np.clip((np.nan_to_num(h,nan=-20)+10)*4+20,0,255).astype('uint8')
for name,(a,b,c,d) in {'N':(690,500,1350,1000),'E':(1100,640,1710,1240),'W':(320,840,960,1440),'S':(440,1320,1100,1840),'C':(860,1000,1460,1500)}.items():
    z=2; im=Image.fromarray(base[b-Y0:d-Y0,a-X0:c-X0]).convert('RGB').resize(((c-a)*z,(d-b)*z)); dr=ImageDraw.Draw(im)
    for i,l in enumerate(out):
        dr.line([((x-a)*z,(y-b)*z) for x,y in l],fill=(255,60,60),width=3)
        x,y=l[len(l)//2]; dr.text(((x-a)*z+3,(y-b)*z),str(i),fill=(255,255,0))
    for gx in range(a//50*50+50,c,50): dr.text(((gx-a)*z,0),str(gx),fill=(0,255,255))
    for gy in range(b//50*50+50,d,50): dr.text((0,(gy-b)*z),str(gy),fill=(0,255,255))
    im.save(f'scratch/s{name}.png')
