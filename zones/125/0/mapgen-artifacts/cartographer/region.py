from PIL import Image
import numpy as np
from scipy import ndimage as nd
H=np.load('scratch/M.npy');V=np.load('scratch/V.npy');S=np.load('scratch/S.npy')
# seal trenches: ground lower than -1.75 near sand counts as sand
for thr in (0.8,1.0,1.2):
    walk=(S<thr)&V
    walk=nd.binary_opening(walk,iterations=1)
    lab,n=nd.label(walk)
    out=np.full(H.shape+(3,),255,'u1')
    seeds={'main':(1000,740),'low':(700,400),'sw':(480,1350),'e':(1500,850),'rock':(960,900),'lowE':(1700,550)}
    ids={k:lab[y*2,x*2] for k,(x,y) in seeds.items()}
    print(thr,ids,{k:int((lab==i).sum()) for k,i in ids.items()})
    cols=[(230,120,40),(60,120,230),(60,180,60),(200,60,200),(120,120,0),(0,180,180)]
    done={}
    for (k,i),c in zip(ids.items(),cols):
        if i and i not in done: out[lab==i]=c; done[i]=1
    out[walk&(out.sum(-1)==765)]=(200,200,200)
    Image.fromarray(out[680:3240,600:3800]).resize((1600,1280)).save(f'scratch/reg{thr}.png')
