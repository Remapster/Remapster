# drawn floor of the big land that lies over missing or sunk ground
import re,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
a=np.array(Image.open('heightmap.islands.webp')); h=-13.37+a[...,0]/255*52.1; bad=(a[...,3]==0)|(h<-6)
import json
R=[]
im=Image.new('L',(8192,8192)); d=ImageDraw.Draw(im)
s=open('out/drawing.svg').read()
for g in re.findall(r'<g id="(?:big-island|west-valley|north-valley|north-east-land|shelf)".*?</g>',s,re.S):
    for f in re.findall(r'<path id="floor[^>]* d="([^"]*)"',g):
        for k,q in enumerate(f.split('M')[1:]): d.polygon([(int(x)*4,int(y)*4) for x,y in re.findall(r'(\d+),(\d+)',q)],fill=0 if k else 1)
fl=np.array(im)>0; e=nd.distance_transform_edt(fl)/4
l,n=nd.label(nd.binary_closing(fl&bad,iterations=4)&fl)
for i,sl in enumerate(nd.find_objects(l)):
    m=l[sl]==i+1
    if m.sum()/16>12: R.append((round(float((e[sl]*(m&bad[sl])).max()),1),round(m.sum()/16),[sl[1].start//4,sl[0].start//4,sl[1].stop//4,sl[0].stop//4]))
print(*sorted(R,reverse=True)[:22],sep='\n')
