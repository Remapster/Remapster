import numpy as np
from PIL import Image
from scipy import ndimage as ni
H=np.load('scratch/H2.npy'); bg=np.load('scratch/bg.npy'); bg=ni.binary_opening(bg,iterations=2)
im=np.asarray(Image.open('views/surface-depth-128-156-256.png').convert('RGB'))[34:2082,34:2082]
sm=ni.gaussian_filter(H,1.5); gy,gx=np.gradient(sm); s=np.hypot(gx,gy)/0.625
mk=[(1130,915),(1345,1032),(1187,1162),(1208,1354),(743,1367),(620,1225),(700,1235),(1360,1090),(1130,950),(1110,960),(1320,900),(1400,720),(1200,1040),(1130,1090),(1100,1180),(1425,1100),(1407,1164),(1130,1340),(760,1160),(740,1240)]
ims=[]
for lim,r in ((0.6,2),(0.6,4),(0.6,6),(0.5,4)):
    bar=ni.binary_dilation((s>=lim)|bg,iterations=r); lab,n=ni.label(~bar)
    ids=set()
    for x,y in mk:
        i,j=int((y/4-156)*8),int((x/4-128)*8); w=lab[i-10:i+11,j-10:j+11]
        if (w>0).any(): ids.add(np.bincount(w[w>0]).argmax())
    m=np.isin(lab,list(ids)); o=im.copy()
    o[m]=(o[m]*.4+np.array([0,255,0])*.6).astype('uint8'); o[(s>=lim)&~bg]=[255,0,0]
    for x,y in mk:
        i,j=int((y/4-156)*8),int((x/4-128)*8); o[i-8:i+9,j-8:j+9]=[0,0,255]
    ims.append(o[:1700:2,::2])
Image.fromarray(np.vstack([np.hstack(ims[:2]),np.hstack(ims[2:])])).save('scratch/mask.png')
