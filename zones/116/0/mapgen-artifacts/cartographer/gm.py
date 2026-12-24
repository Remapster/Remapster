import numpy as np
from PIL import Image
a=np.asarray(Image.open('gamemap.webp').convert('RGB')).astype(int)
for x,y in [(100,350),(180,440),(300,465),(60,480),(330,430),(60,400),(200,400),(20,430),(400,470),(160,370),(480,480),(380,440)]: print((x,y),a[y-1:y+2,x-1:x+2].mean((0,1)).round())
