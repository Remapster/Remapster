import sys; sys.path.insert(0,'scratch')
import numpy as np, pickle
from PIL import Image, ImageDraw
from scipy import ndimage as nd
X0,Y0=320,480
z=np.load('scratch/base.npz'); s=np.load('scratch/s.npy'); ok=z['ok']; h=z['h']
R,P=pickle.load(open('scratch/routes.pkl','rb'))
bar=((s>0.8)|~ok)[::2,::2]
try: 
    from ways import DAMS
except ImportError: DAMS=[]
bi=Image.fromarray(bar.astype(np.uint8)*255); dr=ImageDraw.Draw(bi)
for d in DAMS: dr.line([((x-X0)*2,(y-Y0)*2) for x,y in d],fill=255,width=3)
bar=np.array(bi)>0
D=nd.distance_transform_edt(~bar); free=D>3   # gaps under ~3 px close
mk=np.zeros(bar.shape,bool)
for r in R+list(P.values()):
    for x,y in r: mk[int((y-Y0)*2),int((x-X0)*2)]=1
free|=nd.binary_dilation(mk)&~bar
# geodesic distance
dist=np.full(bar.shape,-1); f=mk.copy(); dist[f]=0; i=0
while f.any():
    i+=1; g=nd.binary_dilation(f,iterations=1)&free&(dist<0); dist[g]=i; f=g
np.save('scratch/dist.npy',dist)
m=dist>=0; print('grown px2',m.sum()/4, 'of', ok.sum()/16)
im=np.zeros((*bar.shape,3),np.uint8)+30; im[ok[::2,::2]]=(110,110,110)
d=np.clip(dist/2/90,0,1)
for k,(a,b) in enumerate(((60,255),(200,60),(90,60))): im[...,k][m]=(a+(b-a)*d[m])
im[bar&ok[::2,::2]]=0
im=Image.fromarray(im); dr=ImageDraw.Draw(im)
for r in R+list(P.values()): dr.line([((x-X0)*2,(y-Y0)*2) for x,y in r],fill=(255,255,255),width=1)
for d in DAMS: dr.line([((x-X0)*2,(y-Y0)*2) for x,y in d],fill=(255,255,0),width=3)
for x in range(350,1760,50): dr.line([((x-X0)*2,0),((x-X0)*2,2816)],fill=(70,70,150)); [dr.text(((x-X0)*2+1,y),str(x),fill=(0,255,255)) for y in (2,700,1400,2100)]
for y in range(500,1888,50): dr.line([(0,(y-Y0)*2),(2880,(y-Y0)*2)],fill=(70,70,150)); [dr.text((x,(y-Y0)*2),str(y),fill=(0,255,255)) for x in (2,700,1400,2100)]
im.crop((0,0,1440,1440)).save('scratch/g_NW.png'); im.crop((1280,400,2700,1560)).save('scratch/g_NE.png'); im.crop((150,1240,1400,2660)).save('scratch/g_SW.png'); im.crop((1080,1160,2240,2400)).save('scratch/g_SE.png')
