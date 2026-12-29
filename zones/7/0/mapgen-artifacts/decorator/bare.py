import sys; sys.path.insert(0,'scratch')
from tor import *
import numpy as np, math
from PIL import Image
from shapely.geometry import LineString
from shapely.ops import linemerge
P=load(); A=dict(all_floor()); F200=A['floor-200']
for i,g in P.items():
    a=g.intersection(F200).area
    if a>.5: print('overlap',i,round(a,1),'of',round(g.area,1))
Image.MAX_IMAGE_PIXELS=None
im=Image.open('heightmap.land.webp'); print(im.size,im.mode)
arr=np.asarray(im.convert('RGBA'))[4000:4800,4900:5600]; print(arr.shape, arr[300,300], arr[50,50])
