import sys
from PIL import Image
# plot frame of the 512 view starts at 34,34 with 1200 px
im=Image.open('views/walls-nest-nest.png').convert('RGB'); s=1200/512
b=(140,175,310,355)
im.crop([int(34+v*s) for v in b]).resize((1530,1620),0).save('scratch/walls-crop.png')
