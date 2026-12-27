import sys;sys.path.insert(0,'scratch')
import json,re,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
exec(open('scratch/h.py').read().split("for y in (815")[0])
spots=[]
for m in (1,2,15,16):
    h,ok=load(m)
    H=np.where(ok,h,np.nan)
    # height change over 4 px (1.25 yalm)
    d=np.zeros(H.shape)
    for ax in (0,1):
        e=np.abs(np.roll(H,-2,ax)-np.roll(H,2,ax)); d=np.fmax(d,np.nan_to_num(e))
    W=Image.new('L',(2048,2048));D=ImageDraw.Draw(W)
    s=open(f'maps/{m}/drawing.svg').read()
    for p in re.findall(r'<path id="(?:wall|ledge)[^>]*? d="([^"]*)"',s):
        n=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',p)]
        if 'Z' in p:n.append(n[0])
        D.line(n,fill=255)
    w=np.array(W)>0
    dist=nd.distance_transform_edt(~w)
    st=(d>1.6)&(dist>6)&(nd.distance_transform_edt(ok)>4)
    lab,n=nd.label(nd.binary_dilation(st,iterations=2))
    for i,sl in enumerate(nd.find_objects(lab),1):
        k=(lab[sl]==i)&st[sl]; a=max(sl[0].stop-sl[0].start,sl[1].stop-sl[1].start)
        if a>=22: print(m,'x',sl[1].start,sl[1].stop,'y',sl[0].start,sl[0].stop,'px',k.sum(),'max step',round(d[sl][k].max(),1))
    im=np.full((2048,2048,3),255,np.uint8); im[ok]=(215,205,180); im[d>1.6]=(90,140,220); im[d>2.4]=(220,60,40); im[w]=0
    Image.fromarray(im).save(f'scratch/steep{m}.png')
def c(m,x,y,s=128): return Image.open(f'scratch/steep{m}.png').crop((x-s//2,y-s//2,x+s//2,y+s//2)).resize((512,512),0)
L=[(15,890,1215),(2,890,1050),(2,780,1560),(2,890,1515),(2,1050,765),(16,1195,875),(1,1024,835),(2,824,825)]
O=Image.new('RGB',(2080,1080))
for i,(m,x,y) in enumerate(L):
    im=c(m,x,y);ImageDraw.Draw(im).text((4,4),f'{m} @{x},{y}',fill='black',font_size=24);O.paste(im,(i%4*520,i//4*540))
O.save('scratch/steep.png')
