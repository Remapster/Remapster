import json,sys
sys.path.insert(0,'scratch')
import numpy as np
from PIL import Image,ImageDraw
a=np.asarray(Image.open('heightmap.reef.webp').convert('RGBA')).astype(int); print(a.shape,a.reshape(-1,4).max(0))
j=json.load(open('heightmap.reef.json'));lo,hi=j['height']['min'],j['height']['max']
h=lo+a[...,0]/255*(hi-lo); ok=a[...,3]>128
# drop within 2 px (1.25 yalm)
from scipy.ndimage import maximum_filter as M,minimum_filter as m
hh=np.where(ok,h,np.nan); H=M(np.where(ok,h,-99),5)-m(np.where(ok,h,99),5)
tex=np.asarray(Image.open('views/floorplan-448-448-1600-1600-x1.png').convert('RGB').resize((3456,3456)))
im=tex.copy()
for t,c in((1.5,(255,200,60)),(2.2,(255,120,0)),(3.5,(220,0,0))):
  k=(H>t)&ok; k=k[896:3200,896:3200]; k=np.asarray(Image.fromarray(k).resize((3456,3456),0)); im[k]=(im[k]*.35+np.array(c)*.65).astype('uint8')
im=Image.fromarray(im)
for i,b in enumerate([(640,820,1000,1180),(960,500,1420,900),(960,860,1300,1230),(640,1130,1000,1420),(940,1130,1420,1420)]):
  im.crop([(b[0]-448)*3,(b[1]-448)*3,(b[2]-448)*3,(b[3]-448)*3]).save(f'scratch/steep{i}.png')
