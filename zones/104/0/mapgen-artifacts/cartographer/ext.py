import numpy as np,re,math
from scipy import ndimage as nd
z=np.load('scratch/b.npz');f=z['f'];X0,Y0=640,580
j=nd.maximum_filter(f,3)-nd.minimum_filter(f,3)  # over 2 cells, 0.6 yalm
def J(x,y): return j[int(round((y-Y0)*4)),int(round((x-X0)*4))]
s=open('out/drawing.svg').read()
def ext(pts):
    # from pts[-1], going on
    a=np.array(pts[-2],float);b=np.array(pts[-1],float)
    # settle onto the seam
    best=max(((J(b[0]+dx,b[1]+dy),dx,dy) for dx in np.arange(-1.5,1.6,.25) for dy in np.arange(-1.5,1.6,.25)))
    b=b+best[1:]; th=math.atan2(*(b-a)[::-1]); out=[]
    for _ in range(20):
        c=max((J(b[0]+math.cos(th+t)*1.25,b[1]+math.sin(th+t)*1.25)-0.15*abs(t),-abs(t),t) for t in np.radians(range(-60,61,6)))
        if c[0]<1.0: break
        th+=c[2]; b=b+[math.cos(th)*1.25,math.sin(th)*1.25]; out.append((b[0],b[1],c[0]))
    return out
from shapely.geometry import LineString
for n in range(302,322):
    m=re.search(r'id="ledge-%d"[^>]* d="M([^"]*)"'%n,s);P=[tuple(map(int,q.split(','))) for q in m.group(1).split(' L')]
    e=ext(P);b=ext(P[::-1])
    def simp(base,e): 
        if len(e)<3:return []
        c=[(round(x),round(y)) for x,y in LineString([base]+[q[:2] for q in e]).simplify(.8).coords][1:]
        return c
    E,Bg=simp(P[-1],e),simp(P[0],b)
    print(n,'start+',Bg,'end+',E)
    new=Bg[::-1]+P+E
    s=s[:m.start(1)]+' L'.join('%d,%d'%q for q in new)+s[m.end(1):]
open('scratch/ext.svg','w').write(s)
from PIL import Image,ImageDraw
g=np.clip((f+9)/14,0,1)*200+30
im=np.dstack([g]*3).astype('uint8'); im[j>1.0]=[255,190,0]
im=Image.fromarray(im); d=ImageDraw.Draw(im)
for n in range(302,322):
    m=re.search(r'id="ledge-%d"[^>]* d="M([^"]*)"'%n,s);P=[tuple(map(int,q.split(','))) for q in m.group(1).split(' L')]
    d.line([((x-X0)*4,(y-Y0)*4) for x,y in P],fill=(255,0,0),width=2)
B=[(1350,612,1410,680),(1215,698,1275,766),(1242,838,1320,926),(930,920,990,965),(795,965,840,1020),(1030,955,1115,1025),(1125,985,1180,1027),(826,1060,900,1150),(838,1158,900,1220),(735,1255,802,1340)]
W=Image.new('RGB',(1960,1500));x=y=h=0
for a in B:
    c=im.crop(tuple(int((v-(X0,Y0)[i%2])*4) for i,v in enumerate(a)));c=c.resize((c.width*3//2,c.height*3//2),0)
    if x+c.width>1960:x=0;y+=h+6;h=0
    W.paste(c,(x,y));x+=c.width+6;h=max(h,c.height)
W.save('scratch/ext.png')
