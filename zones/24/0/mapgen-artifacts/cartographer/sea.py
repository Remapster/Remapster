import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
try:
    import contourpy; print('contourpy')
except Exception as e: print(e)
try:
    import cv2; print('cv2')
except Exception as e: print(e)
im=Image.open('gamemap.webp').convert('RGB'); a=np.array(im).astype(float)
for p in [(700,1450),(1100,1500),(1700,900),(1750,1300),(560,920),(800,1130),(1150,930),(900,700),(1500,1400),(600,1400),(1600,760),(1500,1000),(1000,1700),(500,1700)]:
    x,y=(p[0]+2)//4,(p[1]+1)//4; print(p,a[y-1:y+2,x-1:x+2].mean((0,1)).round())
