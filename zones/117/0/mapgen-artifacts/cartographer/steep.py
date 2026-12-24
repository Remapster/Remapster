import sys; sys.path.insert(0,'.')
import numpy as np, json
from PIL import Image, ImageDraw
from scipy import ndimage as nd
import measure
h=measure.heights('canyon',0,0,2048,2048)
h=h[0] if isinstance(h,tuple) else h
h=np.asarray(h,float); print(h.shape)
s=h.shape[0]//2048
np.save('scratch/h.npy',h.astype('f4'))
g=nd.median_filter(np.nan_to_num(h[560*s:1150*s,830*s:1030*s],nan=60),7)
g=nd.gaussian_filter(g,2);gy,gx=np.gradient(g); m=np.hypot(gx,gy)*3.2  # yalm/yalm
def pic(x0,y0,x1,y1,z,name):
    a=m[(y0-560)*s:(y1-560)*s,(x0-830)*s:(x1-830)*s]
    a=np.repeat(np.repeat(a,z//s,0),z//s,1)
    im=np.full(a.shape+(3,),255,'u1'); im[a>.6]=(200,225,255); im[a>.9]=(120,170,255); im[a>1.19]=(220,60,40)
    im=Image.fromarray(im); d=ImageDraw.Draw(im)
    for x in range(-(-x0//10)*10,x1,10): d.line([((x-x0)*z,0),((x-x0)*z,im.height)],fill=(190,190,190)); d.text(((x-x0)*z+1,1),str(x),fill=0)
    for y in range(-(-y0//10)*10,y1,10): d.line([(0,(y-y0)*z),(im.width,(y-y0)*z)],fill=(190,190,190)); d.text((1,(y-y0)*z),str(y),fill=0)
    im.save('views/'+name)
pic(835,575,1000,735,8,'st1.png'); pic(935,730,1000,910,8,'st2.png'); pic(865,855,1000,1055,8,'st3.png')
# hillocks
H=h[::s,::s]; 
A=nd.median_filter(np.nan_to_num(H,nan=60),15)
from collections import defaultdict
seen={}
for lv in np.arange(-45,45,1.):
    lab,n=nd.label(A>lv)
    for i,sl in enumerate(nd.find_objects(lab),1):
        p=lab[sl]==i; a=p.sum()
        if a>3000 or a<60: continue
        y=(sl[0].start+sl[0].stop)//2; x=(sl[1].start+sl[1].stop)//2
        if not(620<x<1440 and 350<y<1640): continue
        pk=A[sl][p].max()
        yy,xx=np.unravel_index(np.argmax(np.where(p,A[sl],-99)),p.shape)
        k=(xx+sl[1].start,yy+sl[0].start)
        if pk<59 and k not in seen: seen[k]=(round(pk-lv,1),lv,a,[sl[1].start,sl[0].start,sl[1].stop,sl[0].stop])
for k,v in sorted(seen.items(),key=lambda t:-t[1][0])[:60]:
    if v[0]>=4: print(k,v)
