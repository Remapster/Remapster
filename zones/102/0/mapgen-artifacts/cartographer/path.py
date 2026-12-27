# slope-limited least-step path on the plateau height map between two points: is there a real walk down?
import json,heapq,numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
import subprocess,sys
im=Image.open('heightmap.plateau.webp');print(im.mode,im.size)
a=np.asarray(im);print(a.shape,a[2400*1,5200],a[3200,5600])
