import json,numpy as np
from PIL import Image,ImageDraw
im=np.asarray(Image.open('heightmap.tunnels.webp'))
h=im[...,0]*.3059-43.24;h=np.where(im[...,3]<255,np.nan,h)
def rise(n):  # largest rise over n pixels (n/3.2 yalm), 4 directions + diagonals
    r=np.zeros_like(h)
    for dy,dx,k in((0,1,n),(1,0,n),(1,1,round(n/1.414)),(1,-1,round(n/1.414))):
        a=np.roll(h,(dy*k,dx*k),(0,1));d=np.abs(h-a)
        d=np.nan_to_num(np.roll(d,(-dy*(k//2),-dx*(k//2)),(0,1)));r=np.maximum(r,d)
    return r
R=rise(4) # 1.25 yalm run: 50 deg = 1.49
def pic(b,z,f):
    x0,y0,x1,y1=[2*v for v in b]
    s=R[y0:y1,x0:x1];c=np.zeros(s.shape+(3,),np.uint8)+235
    g=np.nan_to_num(h[y0:y1,x0:x1],nan=-20);c[...]=np.clip((g+36)*25+60,0,255)[...,None]
    c[(s>=1.0)]=(250,210,90);c[s>=1.5]=(240,130,30);c[s>=1.8]=(200,0,0)
    i=Image.fromarray(c).resize(((x1-x0)*z//2,(y1-y0)*z//2),0);d=ImageDraw.Draw(i)
    for v in range(b[0]//10*10+10,b[2],10):d.line([((v-b[0])*z,0),((v-b[0])*z,6)],fill=(0,0,255));d.text(((v-b[0])*z+2,4),str(v),fill=(0,0,255))
    for v in range(b[1]//10*10+10,b[3],10):d.line([(0,(v-b[1])*z),(6,(v-b[1])*z)],fill=(0,0,255));d.text((8,(v-b[1])*z-5),str(v),fill=(0,0,255))
    i.save(f)
pic((1275,800,1415,865),10,'scratch/banks.png')
pic((1430,745,1465,775),20,'scratch/sill.png')
pic((1160,795,1215,850),12,'scratch/p1.png');pic((1030,1000,1080,1050),12,'scratch/p2.png')
a=Image.open('scratch/p1.png');b=Image.open('scratch/p2.png');o=Image.new('RGB',(a.width+b.width+20,max(a.height,b.height)),'white');o.paste(a,(0,0));o.paste(b,(a.width+20,0));o.save('scratch/pair.png')
# steep places with no wall within 3 px, whole map
import re
d=open('out/drawing.svg').read();L=Image.new('1',(2048,2048));dr=ImageDraw.Draw(L)
for m in re.finditer(r'id="(?:wall|ledge)-\S+".*? d="([^"]*)"',d):
    p=[tuple(map(int,x)) for x in re.findall(r'(\d+),(\d+)',m[1])];dr.line(p+([p[0]] if 'Z' in m[1] else []),fill=1,width=9)
N=np.kron(np.asarray(L),np.ones((2,2),bool));S=(R>=1.5)&~N&~np.isnan(h)
from collections import Counter
c=Counter((x//2//10*10,y//2//10*10) for y,x in zip(*np.nonzero(S)));print([k for k in c.items() if k[1]>=12])
