import re
from PIL import Image,ImageDraw
im=Image.open('views/main-tex-192-186-144.png').convert('RGB'); print(im.size)
# plot area: labels u=192 at x34, u=336 at x1634 ; v=186..330 at y34..1634 (v192 at 100)
f=1600/144
im=Image.blend(im,Image.new('RGB',im.size,'white'),.45)
d=ImageDraw.Draw(im)
for p in re.findall(r' d="([^"]+)"',open('views/walls-all.svg').read()):
    n=[float(x) for x in re.findall(r'-?[\d.]+',p)]
    P=[(34+(n[i]/4-192)*f,34+(n[i+1]/4-186)*f) for i in range(0,len(n)-1,2)]
    if 'Z' in p:P.append(P[0])
    d.line(P,fill='#e000a0',width=4)
im.crop((90,400,1640,1230)).save('views/overlay.png')
