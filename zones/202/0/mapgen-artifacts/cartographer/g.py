import numpy as np
from PIL import Image
im=np.array(Image.open('heightmap.arena.webp').convert('RGBA'));h=5.01+im[...,0]/255*29.9
xs=list(range(700,861,10));print('y   ',*[f'{x:5d}' for x in xs])
for y in range(372,432,3):print(y,*[f'{h[y,x]:5.1f}' if im[y,x,3] else '  -  ' for x in xs])
