import re,sys
t=open('scratch/base.svg').read();print(t[:600])
from PIL import Image
im=Image.open('views/walls-all-cavern.png');print(im.size)
im.crop((430,440,800,860)).resize((1480,1680),3).save('views/wallcrop.png')
