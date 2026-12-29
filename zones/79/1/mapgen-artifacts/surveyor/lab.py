import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy import ndimage as ni
H=np.load('scratch/H2.npy'); bg=ni.binary_opening(np.load('scratch/bg.npy'),iterations=2)
sm=ni.gaussian_filter(H,1.5); gy,gx=np.gradient(sm); s=np.hypot(gx,gy)/0.625
bar=ni.binary_dilation((s>=0.55)|bg,iterations=4); lab,n=ni.label(~bar)
a=np.bincount(lab.ravel()); keep=[k for k in range(1,n+1) if a[k]>64*8]
rng=np.random.default_rng(4); col=np.zeros((n+1,3),'uint8'); 
for k in keep: col[k]=rng.integers(90,255,3)
o=col[lab]; o[(s>=0.55)&~bg]=[255,0,0]
I=Image.fromarray(o[:1700]); d=ImageDraw.Draw(I); f=ImageFont.load_default(26)
for k in keep:
    m=lab==k; dt=ni.distance_transform_edt(m); y,x=np.unravel_index(dt.argmax(),dt.shape)
    d.text((x-14,y-14),str(k),fill=(0,0,0),font=f)
    print(k,round(a[k]/64),'uv',round(128+x/8),round(156+y/8),'h',*np.round(np.percentile(H[m],[2,50,98]),1))
for u in range(128,384,16): d.line([((u-128)*8,0),((u-128)*8,1700)],fill=(120,120,120)); d.text(((u-128)*8+2,2),str(u),fill=(255,255,255),font=f)
for v in range(160,368,16): d.line([(0,(v-156)*8),(2048,(v-156)*8)],fill=(120,120,120)); d.text((2,(v-156)*8),str(v),fill=(255,255,255),font=f)
I.save('scratch/lab.png'); np.save('scratch/lab.npy',lab)
