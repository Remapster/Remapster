import json,re,numpy as np
from PIL import Image
from scipy import ndimage as N
from shapely.geometry import Polygon,Point
Image.MAX_IMAGE_PIXELS=None
t=json.load(open('texturemap.L0.json')); G=t['grid']; im=np.full((G,G,3),250,np.uint8)
for k in t['tiles']: im[k['y']:k['y']+k['h'],k['x']:k['x']+k['w']]=np.asarray(Image.open(k['file']).convert('RGB'))
s=G//2048
im=im.reshape(2048,s,2048,s,3).mean((1,3))
rb=im[...,0]-im[...,2]
print('scale',s,'sand sample',im[1230,1130],'rock',im[1230,1090])
rock=(rb<22)&(im[...,0]<235)
rock=N.binary_opening(rock)
lab,n=N.label(rock); 
d=re.search(r'id="floor-1"[^>]* d="([^"]*)"',open('drawing.svg').read())[1]
R=[Polygon([tuple(map(int,q)) for q in re.findall(r'(\d+),(\d+)',p)]) for p in d.split('Z') if p.strip()]
F=R[0]
for h in R[1:]: F=F.difference(h)
for i,o in enumerate(N.find_objects(lab),1):
    h,w=o[0].stop-o[0].start,o[1].stop-o[1].start
    if max(h,w)<7 or max(h,w)>60: continue
    c=N.center_of_mass(lab[o]==i); x,y=o[1].start+c[1],o[0].start+c[0]
    if not F.contains(Point(x,y)): continue
    a=(lab[o]==i).sum()
    print(f'({x:.0f},{y:.0f}) {w}x{h} area {a} rb {rb[o][lab[o]==i].mean():.0f} edge {F.exterior.distance(Point(x,y)):.0f}')
