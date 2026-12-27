import sys,os
sys.path.insert(0,os.getcwd())
import numpy as np, ximap, measure, json
from PIL import Image
from scipy import ndimage as nd
# 4 px per map px, window 420..1500 x 540..1540
U0,V0,U1,V1=416,536,1504,1544
side=json.load(open('texturemap.forest.json')); 
im=ximap.sample('.','texturemap.forest',side,(U0,V0,U1,V1),((U1-U0)*4,(V1-V0)*4)).convert('RGB')
a=np.asarray(im).astype(float)
h,k,_=measure.heights('forest',U0,V0,U1,V1)
np.savez_compressed('scratch/d.npz',a=a.astype(np.uint8),h=h)
print(a.shape,h.shape,k)
b=nd.uniform_filter(a,(9,9,1))
for x,y,n in [(780,628,'clear'),(812,680,'narrow'),(740,600,'grass'),(895,660,'river'),(860,740,'landing'),(800,1400,'sand'),(700,780,'river'),(868,660,'bank'),(970,1440,'beach'),(806,1275,'dirt?')]:
    j,i=(x-U0)*4,(y-V0)*4; print(n,b[i,j],h[i,j])
