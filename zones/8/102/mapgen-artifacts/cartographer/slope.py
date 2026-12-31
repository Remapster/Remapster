import sys,os; sys.path.insert(0,os.getcwd())
import numpy as np, measure
from scipy import ndimage as nd
from PIL import Image, ImageDraw
U0,V0,U1,V1=560,500,1500,1600
f,k,o,_=measure.floor_heights('gully',U0,V0,U1,V1)
ok=np.isfinite(f)
w=nd.gaussian_filter(ok.astype(float),1.0); g=nd.gaussian_filter(np.where(ok,f,0),1.0)/np.maximum(w,1e-6); g[~ok]=np.nan
gy,gx=np.gradient(g); s=np.degrees(np.arctan(np.hypot(gx,gy)*3.2)); 
flat=ok&(np.nan_to_num(s,nan=90)<45)
lab,n=nd.label(nd.binary_opening(flat,iterations=1))
main=lab==lab[790-V0,900-U0]
np.savez('scratch/s.npz',f=f,g=g,s=s,main=main)
print(main.sum(), [ (U,V,bool(main[V-V0,U-U0])) for U,V in [(630,900),(760,1020),(850,1150),(1240,1050),(1450,1550),(680,1260),(930,730),(1000,740),(1210,1070),(1280,1000)]])
Z=3
def pic(name,x0,y0,x1,y1,lines=()):
    a=slice(y0-V0,y1-V0),slice(x0-U0,x1-U0)
    S=np.nan_to_num(s[a],nan=0); G=np.nan_to_num(g[a],nan=-99); O=ok[a]; M=main[a]
    im=np.zeros(S.shape+(3,),float)+255
    base=np.stack([235-S*1.2,235-S*2.2,225-S*2.4],-1)
    im[O]=base[O]; m=O&~M; im[m]=im[m]*.55+np.array([90,90,220])*.45
    im=np.repeat(np.repeat(np.clip(im,0,255),Z,0),Z,1)
    G=nd.zoom(G,Z,order=1); q=np.floor(G)
    e=np.zeros(q.shape,bool); e[1:]|=q[1:]!=q[:-1]; e[:,1:]|=q[:,1:]!=q[:,:-1]; e&=G>-60
    im[e]=im[e]*.5
    I=Image.fromarray(im.astype('uint8')); d=ImageDraw.Draw(I)
    for u in range((x0+19)//20*20,x1,20): d.line([((u-x0)*Z,0),((u-x0)*Z,I.height)],fill=(0,150,150) if u%100 else (220,0,0)); d.text(((u-x0)*Z+2,0),str(u),fill=(0,0,0))
    for v in range((y0+19)//20*20,y1,20): d.line([(0,(v-y0)*Z),(I.width,(v-y0)*Z)],fill=(0,150,150) if v%100 else (220,0,0)); d.text((0,(v-y0)*Z+1),str(v),fill=(0,0,0))
    for L in lines: d.line([((x-x0)*Z,(y-y0)*Z) for x,y in L],fill=(255,0,255),width=3)
    I.save(name)
if __name__=='__main__':
    pic('scratch/a.png',750,510,1090,880); pic('scratch/b.png',560,770,900,1070); pic('scratch/c.png',660,1000,960,1360)
    pic('scratch/d.png',930,800,1200,1100); pic('scratch/e.png',1060,960,1340,1230)
