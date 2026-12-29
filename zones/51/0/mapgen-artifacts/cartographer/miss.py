import sys; sys.path[:0]=['scratch']
import numpy as np,re
from PIL import Image,ImageDraw
from scipy import ndimage as nd
r=np.load('scratch/rng.npy'); X0,Y0=320,250
M=((r>1.1)&(r<200)).reshape(1590,4,1440,4).any((1,3))
im=Image.new('L',(1440,1590),0); d=ImageDraw.Draw(im)
for s in re.findall(r'data-layer="(?:walls|interiors)"[^>]* d="([^"]+)"',open('out/drawing.svg').read()):
    p=[(int(a)-X0,int(b)-Y0) for a,b in re.findall(r'(-?\d+),(-?\d+)',s)]
    if s.strip().endswith('Z'): p.append(p[0])
    d.line(p,fill=255)
D=nd.distance_transform_edt(np.array(im)==0); miss=M&(D>4.5)
l,n=nd.label(nd.binary_dilation(miss,iterations=1),np.ones((3,3))); sz=np.bincount(l.ravel())
ob=nd.find_objects(l); R=[(max(o[0].stop-o[0].start,o[1].stop-o[1].start),o[1].start+X0,o[0].start+Y0,o[1].stop+X0,o[0].stop+Y0) for o in ob]
R.sort(reverse=True); print('steep px',M.sum(),'missed',miss.sum()); print(R[:40])
