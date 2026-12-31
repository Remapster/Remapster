import sys
from PIL import Image
im=Image.open('preview/map.png').convert('RGB'); print(im.size); k=im.size[0]/2048
for n,b in {'all':(430,370,1660,1650),'nw':(530,380,1080,860),'n':(980,520,1560,1060),'w':(440,730,1020,1240),'sw':(460,1040,1200,1640),'se':(1100,980,1660,1580)}.items():
    c=im.crop([round(v*k) for v in b]); s=(1300 if n=='all' else 1500)/c.size[0]; c.resize((round(c.size[0]*s),round(c.size[1]*s)),3).save(f'scratch/v-{n}.png')
