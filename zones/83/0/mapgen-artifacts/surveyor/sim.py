import numpy as np, json, sys
from PIL import Image
from scipy import ndimage as nd
H=np.load('scratch/H.npy'); W=~np.isnan(H)
B=json.load(open('scratch/boxes.json'))
R=np.zeros_like(W)
for x0,y0,x1,y1,h in B:
    s=np.s_[y0*4:y1*4,x0*4:x1*4]; R[s]|=(H[s]>=h)
K=W&~R
lab,n=nd.label(K); sz=np.bincount(lab.ravel())/16
big=[i for i in np.argsort(-sz) if i and sz[i]>25]
print('kept',K.sum()/16,'removed',R.sum()/16)
for i in big[:40]:
    o=nd.find_objects((lab==i).astype(int))[0]; hh=H[lab==i]
    print(i,round(sz[i]),'box',[o[1].start/4,o[0].start/4,o[1].stop/4,o[0].stop/4],'h',np.percentile(hh,[2,50,98]).round())
import colorsys
im=np.full(W.shape+(3,),255,np.uint8)
t=np.clip((H-22)/58,0,1); t=np.nan_to_num(t)
cm=np.stack([np.interp(t,[0,.3,.5,.75,1],c) for c in ([20,0,0,250,255],[40,120,190,220,60],[160,200,60,40,40])],-1)
im[W]=cm[W]; im[R]=(im[R]*.15+200*.85).astype(np.uint8)
im=Image.fromarray(im).crop((460,440,1440,1700)).resize((1470,1890)); im.save('scratch/sim.png')
