import sys; sys.path.insert(0,'scratch')
import numpy as np, pickle
from PIL import Image, ImageDraw
from scipy import ndimage as nd
X0,Y0,X1,Y1=320,480,1760,1888
z=np.load('scratch/base.npz'); s=np.load('scratch/s.npy')[::2,::2]; ok=z['ok'][::2,::2]
R,P=pickle.load(open('scratch/routes.pkl','rb'))
box=(X0*2,Y0*2,X1*2,Y1*2)
A=np.asarray(Image.open('scratch/full.png').crop(box)).astype(float); B=np.asarray(Image.open('scratch/l0.png').crop(box)).astype(float)
tree=(np.abs(A-B).sum(2)>30).astype(float); T=nd.gaussian_filter(tree,3)   # 1.5 px sigma
Image.fromarray((T*255).astype(np.uint8)).save('scratch/tree.png')
big=np.load('scratch/gmd.npy')[Y0:Y1,X0:X1]; g=nd.gaussian_filter(big,2.5)
rt=np.zeros(ok.shape,bool)
for r in R+list(P.values()):
    for x,y in r: rt[int((y-Y0)*2),int((x-X0)*2)]=1
G=np.repeat(np.repeat(g>9,2,0),2,1)&ok
lab,n=nd.label(G); keep=np.unique(lab[nd.binary_dilation(rt,iterations=6)]); G=np.isin(lab,keep[keep>0])
np.save('scratch/G.npy',G)
dG=nd.distance_transform_edt(~G)/2; dR=nd.distance_transform_edt(~rt)/2
if __name__=='__main__':
    v=np.clip(T*160+40,0,255).astype(np.uint8); im=np.dstack([v//2,v,v//2]); im[~ok]=(30,30,40); im[G]=im[G]//2+np.array([120,70,0],np.uint8); im[(s>.8)&ok]=(255,40,40); im[rt]=(255,255,255)
    im=Image.fromarray(im); dr=ImageDraw.Draw(im)
    for x in range(350,1760,50): [dr.text(((x-X0)*2+1,y),str(x),fill=(0,255,255)) for y in (2,700,1400,2100)]; dr.line([((x-X0)*2,0),((x-X0)*2,2816)],fill=(60,60,130))
    for y in range(500,1888,50): [dr.text((x,(y-Y0)*2),str(y),fill=(0,255,255)) for x in (2,700,1400,2100)]; dr.line([(0,(y-Y0)*2),(2880,(y-Y0)*2)],fill=(60,60,130))
    im.save('scratch/G.png')
