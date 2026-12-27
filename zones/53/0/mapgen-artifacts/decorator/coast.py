import numpy as np
from PIL import Image
im=Image.open('heightmap.street.webp');a=np.array(im);print(im.size,im.mode,a.min(axis=(0,1)),a.max(axis=(0,1)))
for p in [(960,1400),(675,1290),(690,1400),(100,100)]: print(p,a[p[1],p[0]] if a.shape[0]==2048 else a[p[1]//2,p[0]//2])
try:
  import cv2;print('cv2')
except Exception as e:print(e)
