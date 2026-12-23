import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
im=Image.open('texturemap.street.webp').convert('RGB')
im=im.resize((2048,2048), Image.BOX)
a=np.asarray(im).astype(int)
np.save('scratch/tex2048.npy', a.astype(np.uint8))
for x,y in [(1300,1100),(1450,1150),(1400,1050),(1200,1300),(1600,1100),(1550,1350),(830,600),(760,600)]:
    print((x,y), a[y,x])
