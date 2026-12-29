from PIL import Image,ImageDraw
import numpy as np,re,sys
h=np.load('scratch/h.npy')
# to 1 px cells: median of 2x2
H=np.nanmedian(np.stack([h[i::2,j::2] for i in(0,1) for j in(0,1)]),0)
np.save('scratch/H1.npy',H)
P=np.pad(H,2,mode='edge')
gx=(P[2:-2,3:-1]-P[2:-2,1:-3])/(2*.625);gy=(P[3:-1,2:-2]-P[1:-3,2:-2])/(2*.625)
S=np.degrees(np.arctan(np.hypot(gx,gy)))
np.save('scratch/S.npy',S)
def pic(b,z,out):
    x0,y0,x1,y1=b
    Hc=H[y0:y1,x0:x1];Sc=S[y0:y1,x0:x1]
    t=np.clip((np.nan_to_num(Hc,nan=-5)+5)/16,0,1)[...,None]
    base=np.array([40,60,120])*(1-t)+np.array([170,230,170])*t
    for lo,c in((32,(230,220,60)),(42,(255,150,20)),(50,(220,30,30))):base[Sc>=lo]=np.array(c)*(.55+.45*t[Sc>=lo])
    base[np.isnan(Hc)]=255
    im=Image.fromarray(base.astype('uint8')).resize(((x1-x0)*z,(y1-y0)*z),0);d=ImageDraw.Draw(im)
    svg=open('out/drawing.svg').read()
    for m in re.finditer(r'<path id="(wall|ledge)-[^>]* d="([^"]*)"',svg):
        p=[tuple((float(v)-o+.5)*z for v,o in zip(q.split(','),(x0,y0))) for q in re.findall(r'[-\d.]+,[-\d.]+',m[2])]
        if 'Z' in m[2]:p.append(p[0])
        d.line(p,fill=(255,0,255),width=2)
    for y in range((y0+7)//8*8,y1,8):
        for x in range((x0+7)//8*8,x1,8):
            v=H[y,x]
            if v==v:d.text(((x-x0)*z,(y-y0)*z),'%d'%round(v),fill=(0,0,0))
    for x in range((x0+15)//16*16,x1,16):d.line([((x-x0)*z,0),((x-x0)*z,8)],fill=0);d.text(((x-x0)*z,8),str(x),fill=(0,0,255))
    for y in range((y0+15)//16*16,y1,16):d.line([(0,(y-y0)*z),(8,(y-y0)*z)],fill=0);d.text((8,(y-y0)*z),str(y),fill=(0,0,255))
    im.save(out)
if __name__=='__main__':
    for i,b in enumerate([(848,1012,1050,1152),(848,1130,1050,1280),(980,1012,1112,1150),(1040,888,1176,1024),(1140,888,1304,960)]):pic(b,8 if i!=0 and i!=1 else 7,'scratch/p%d.png'%i)
