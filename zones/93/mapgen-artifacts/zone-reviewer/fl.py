import re,subprocess,sys
from PIL import Image
for m,pts in {3:[(1090,1036),(1090,1076),(1090,1003),(1060,1040)],5:[(960,972),(960,1010),(955,942),(960,990)],7:[(976,960),(1010,960),(940,955),(992,960)]}.items():
    f={3:'sheet-map+texture.ground+height.ground+gamemap-960-970-1140-1130-x4',5:'sheet-map+texture.mine+height.mine+gamemap-880-920-1080-1070-x4',7:'sheet-map+texture.bridge+height.bridge+gamemap-900-880-1100-1080-x4'}[m]
    o={3:(960,970),5:(880,920),7:(900,880)}[m]
    im=Image.open(f'maps/{m}/views/{f}.png').convert('RGB')
    print(m,[(p,'#%02x%02x%02x'%im.getpixel((38+(p[0]-o[0])*4,107+(p[1]-o[1])*4))) for p in pts])
