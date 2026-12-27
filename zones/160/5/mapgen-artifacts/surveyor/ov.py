import re,sys
from PIL import Image,ImageDraw
im=Image.open('views/cave-tex-175-165-130-filter-gamma2.5.png').convert('RGB')
s=(1225-43.5)/(304-176)/4
f=lambda x,y:(43.5+(x-704)*s,136+(y-704)*s)
d=ImageDraw.Draw(im)
for p in re.findall(r' d="([^"]+)"',open('views/walls-all.svg').read()):
  for sub in re.split('M',p)[1:]:
    n=[float(v) for v in re.findall(r'-?[\d.]+',sub)]
    q=[f(*c) for c in zip(n[::2],n[1::2])]
    if 'z' in sub.lower():q.append(q[0])
    d.line(q,fill=(255,0,220),width=3)
im.crop((270,70,1010,1200)).save(sys.argv[1])
