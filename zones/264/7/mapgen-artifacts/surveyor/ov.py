import re
from PIL import Image,ImageDraw
im=Image.open('views/forest-tex-212-225-86-filter-dark.png').convert('RGB') if __import__('os').path.exists('views/forest-tex-212-225-86-filter-dark.png') else Image.open(sorted(__import__('glob').glob('views/forest-tex-212-225-86*dark*.png'))[-1]).convert('RGB')
d=ImageDraw.Draw(im);k=1400/86
for p in re.findall(r' d="([^"]+)"',open('views/walls-forest.svg').read()):
    q=[tuple(map(float,x)) for x in re.findall(r'(-?[\d.]+),(-?[\d.]+)',p)]
    q=[(34+(x/4-212)*k,34+(y/4-225)*k) for x,y in q]
    d.line(q,fill=(255,0,220),width=4)
im.save('scratch/ov.png')
