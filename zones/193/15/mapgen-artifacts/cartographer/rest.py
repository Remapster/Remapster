import re,numpy as np
from PIL import Image
from scipy import ndimage as nd
from shapely.geometry import LineString,Point,Polygon,box
m=np.array(Image.open('heightmap.L0.webp'))[...,3]<128
s=open('out/drawing.svg').read()
L=[(i,LineString([tuple(map(int,p.split(','))) for p in re.findall(r'-?\d+,-?\d+',d)])) for i,d in re.findall(r'<path id="((?:wall-|ledge)[^"]*)"[^>]* d="([^"]*)"',s)]
l,n=nd.label((m[1000:3200,1400:2600]),np.ones((3,3)))
print('undrawn blobs over 15 px2, inside the floor')
fl=[[tuple(map(int,p.split(','))) for p in re.findall(r'-?\d+,-?\d+',q)] for q in re.search(r'id="floor-2"[^>]* d="([^"]*)"',s).group(1).split('Z') if ',' in q]
F=Polygon(fl[0],fl[1:]).buffer(0)
for i,o in enumerate(nd.find_objects(l),1):
    c=nd.binary_fill_holes(l[o]==i).sum()/4; x0,x1,y0,y1=(o[1].start+1400)/2,(o[1].stop+1400)/2,(o[0].start+1000)/2,(o[0].stop+1000)/2
    q=Point((x0+x1)/2,(y0+y1)/2); t=min((round(w.distance(q),1),k) for k,w in L)
    if 12<c<1000 and F.contains(q) and t[0]>4: print((q.x,q.y),'size',x1-x0,y1-y0,'px2',c,t)
print('drops')
for a in '741,1327 923,1391 921,1430 879,1253 1071,1253 878,934 807,1046 1114,1070 998,1390 999,1430 922,1298 998,1298 1178,1326 1066,871 1002,1063 788,1572 1061,1123 1123,1436 797,1444 867,1051'.split():
    p=Point(*map(int,a.split(','))); print(a,min((round(w.distance(p),1),k) for k,w in L))
