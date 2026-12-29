import re
from PIL import Image,ImageDraw
s=open('views/walls-cavern.svg').read()
print(s[:600])
im=Image.open('views/cavern-tex-217.5-195-105-filter-gamma2.png').convert('RGB')
d=ImageDraw.Draw(im)
k=1400/105
for p in re.findall(r'\sd="([^"]+)"',s):
    n=[float(x) for x in re.findall(r'-?\d+\.?\d*',p)]
    q=[((n[i]/4-217.5)*k+34,(n[i+1]/4-195)*k+34) for i in range(0,len(n)-1,2)]
    print(p[:60],len(q))
    d.line(q,fill=(255,0,255),width=3)
im.save('scratch/wall.png')
