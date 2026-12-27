import numpy as np
from PIL import Image
m=np.load('scratch/m.npz');im=np.array(Image.open('scratch/seg.png'))//2+110
im[~m['Wf']]=255
im[m['sg']]=[255,0,255];im[m['pocket']]=[0,0,0];im[m['wat']]=[0,90,255]
Image.fromarray(im.astype('u1')).crop((980,1450,2060,2560)).save('views/p1.png')
Image.fromarray(im.astype('u1')).crop((2000,1500,3400,2740)).save('views/p2.png')
