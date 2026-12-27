from PIL import Image, ImageDraw
import numpy as np, json
from scipy import ndimage as nd
M=np.load('scratch/M.npy');V=np.load('scratch/V.npy')
H=np.where(V,M,14.85)
yy,xx=np.mgrid[0:4096,0:4096]/2.
def lin(x,a,b): return np.clip((x-a)/(b-a),0,1)
t=np.where(yy<1345,lin(xx,505,555),lin(xx,570,625))
t=np.where(yy<1195,1.0,t)
L=11.0-6*t
band=(H<L)
Tun=np.array(Image.open('heightmap.tunnels.webp'))[::2,::2,3]>0
# trenches inside the sand are filled: any low ground not in the big low desert
low=(H<-5)
lab,n=nd.label(low); sz=nd.sum(low,lab,range(n+1))
big=np.isin(lab,[i for i in range(1,n+1) if sz[i]>150000])
R=band&~big
R=nd.binary_opening(R,iterations=2)
lab,n=nd.label(R)
i=lab[740*2,1000*2]; R=lab==i
R=nd.binary_closing(R,iterations=3)
R=nd.binary_fill_holes(R) if False else R
# holes: keep the large
hl,n=nd.label(~R); sz=nd.sum(~R,hl,range(n+1))
for k in range(1,n+1):
    ys=None
    if sz[k]<3000: R[hl==k]=True
    else:
        o=nd.find_objects((hl==k).astype(int))[0]; print('hole/out',k,sz[k]/4,[o[1].start/2,o[0].start/2,o[1].stop/2,o[0].stop/2])
np.save('scratch/R.npy',R);np.save('scratch/big.npy',big)
im=np.full(R.shape+(3,),255,'u1'); im[R]=(234,200,131); im[big]=(180,200,230)
Image.fromarray(im[680:3240,600:3800]).resize((1600,1280)).save('scratch/R.png')
