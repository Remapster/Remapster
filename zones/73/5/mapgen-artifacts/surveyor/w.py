import re
from PIL import Image,ImageDraw
s=open('views/walls-all.svg').read()
bg=Image.open('views/halls-tex-192-192-128.png').convert('RGB')
im=bg.crop((35,35,1435,1435)); k=1400/128
im=Image.blend(im,Image.new('RGB',im.size,'white'),.5); d=ImageDraw.Draw(im)
for p in re.findall(r' d="([^"]+)"',s):
    q=[(float(a)/4,float(b)/4) for a,b in re.findall(r'(-?[\d.]+),(-?[\d.]+)',p)]
    if p.strip().endswith('Z'): q.append(q[0])
    d.line([((a-192)*k,(b-192)*k) for a,b in q],fill=(220,0,180),width=4)
im.save('views/wz.png')
