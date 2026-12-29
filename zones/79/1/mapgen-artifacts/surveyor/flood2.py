import numpy as np
from PIL import Image
from scipy import ndimage as ni
im=np.asarray(Image.open('views/surface-depth-128-156-256.png').convert('RGB'))[34:2082,34:2082]
f=im.astype(float)
# order the ramp: sample colours by luminance
lum=[email]([.299,.587,.114]); 
bg=(abs(f[...,0]-f[...,2])<3)&(f[...,0]>190)
a,b=np.percentile(lum[~bg],[0.05,99.95]); print(a,b)
H=(lum-a)/(b-a)*62.3-12.6
for (u,v,h) in [(283,230,10),(288,230,15.75),(279,230,7.88),(316,222,19.1),(278,200,23.75),(180,330,11.4),(300,300,2.06),(155,293,-.1),(260,260,22.1),(345,165,39.5)]:
    print(u,v,h,round(H[int((v-156)*8),int((u-128)*8)],1))
H=ni.median_filter(H,7); np.save('scratch/H2.npy',H); np.save('scratch/bg.npy',bg)
sm=ni.gaussian_filter(H,1.5); gy,gx=np.gradient(sm); s=np.hypot(gx,gy)/0.625
mk=[(1130,915),(1345,1032),(1187,1162),(743,1367),(816,1327),(975,1134),(992,1327),(1407,1158),(626,1230)]
ims=[]
for lim in (0.4,0.55,0.7,0.9):
    lab,n=ni.label((s<lim)&~bg); m=np.zeros(H.shape,bool)
    for x,y in mk:
        i,j=int((y/4-156)*8),int((x/4-128)*8)
        w=lab[i-8:i+9,j-8:j+9]; k=np.bincount(w[w>0]) if (w>0).any() else [0]
        if len(k)>1: m|=lab==k.argmax()
    print(lim,m.sum()/64)
    o=im.copy(); o[m]=(o[m]*.4+np.array([0,255,0])*.6).astype('uint8'); o[(s>=lim)&~bg]=[255,0,0]
    ims.append(o[:1700:2,::2])
Image.fromarray(np.vstack([np.hstack(ims[:2]),np.hstack(ims[2:])])).save('scratch/flood.png')
