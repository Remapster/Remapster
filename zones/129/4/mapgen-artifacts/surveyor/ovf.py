import re
from PIL import Image,ImageDraw
im=Image.open('views/cave-tex-204-210-116.png').convert('RGB')
s=1400/116/4
d=ImageDraw.Draw(im)
cl={}
for m in re.finditer(r'class="([^"]*)"[^>]* d="([^"]*)"',open('views/walls-all.svg').read()):
    cl[m[1]]=cl.get(m[1],0)+1
    p=[tuple(map(float,a)) for a in re.findall(r'(-?[\d.]+),(-?[\d.]+)',m[2])]
    p=[(34+(x-816)*s,34+(y-840)*s) for x,y in p]
    d.line(p,fill=(255,0,200),width=4)
print(cl); im.save('views/ovfinal.png')
