import sys; sys.path.insert(0,'scratch')
import numpy as np, pickle, colorsys
from PIL import Image, ImageDraw
from ways import W,POCK
X0,Y0=320,480
z=np.load('scratch/base.npz'); s=np.load('scratch/s.npy'); ok=z['ok']; h=z['h']

def tile(name,a,b,c,d,k=2,lines=(),pts=True):
    sl=np.s_[(b-Y0)*4:(d-Y0)*4:4//k,(a-X0)*4:(c-X0)*4:4//k]
    H=np.where(ok[sl],h[sl],0); t=np.clip((H+5)/50,0,1)
    im=np.stack([np.interp(t,[0,.2,.4,.6,.8,1],c) for c in ([70,60,60,170,230,200],[70,130,190,200,140,60],[160,200,140,70,50,40])],-1).astype(np.uint8); im[~ok[sl]]=(35,35,45); im[(s[sl]>.85)&ok[sl]]=(0,0,0)
    im=Image.fromarray(im); dr=ImageDraw.Draw(im); f=lambda p:((p[0]-a)*k,(p[1]-b)*k)
    for x in range(a//50*50+50,c,50): dr.line([f((x,b)),f((x,d))],fill=(120,120,120)); dr.text(f((x+1,b)),str(x),fill=(255,255,255))
    for y in range(b//50*50+50,d,50): dr.line([f((a,y)),f((c,y))],fill=(120,120,120)); dr.text(f((a,y)),str(y),fill=(255,255,255))
    for l,col,w in lines: dr.line([f(p) for p in l],fill=col,width=w)
    if pts:
        for w in W+list(POCK.values()):
            for p in w: x,y=f(p); dr.ellipse((x-3,y-3,x+3,y+3),fill=(255,0,255))
    im.save(f'scratch/t_{name}.png')
T={'NW':(330,500,1000,1220),'NE':(960,680,1680,1260),'SW':(400,1100,960,1800),'SE':(860,1060,1440,1680)}
if __name__=='__main__':
    R,P=pickle.load(open('scratch/routes.pkl','rb'))
    for n,t in T.items(): tile(n,*t,lines=[(r,(255,255,255),2) for r in R+list(P.values())])
