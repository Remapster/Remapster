import re
from PIL import Image,ImageDraw
im=Image.open('views/fort-tex-110-255-90.png').convert('RGB')
# axis ticks: u 112->61, 200->1234 ; v 256->47, 344->1221
fx=lambda u:61+(u-112)*(1234-61)/88
fy=lambda v:47+(v-256)*(1221-47)/88
d=ImageDraw.Draw(im)
for m in re.finditer(r'<path[^>]*\bd="([^"]*)"',open('views/walls-all.svg').read()):
    for sub in m.group(1).split('M'):
        n=[float(x) for x in re.findall(r'-?\d+\.?\d*',sub)]
        P=[(fx(a/4),fy(b/4)) for a,b in zip(n[::2],n[1::2])]
        if 'Z' in sub or 'z' in sub: P.append(P[0])
        if len(P)>1: d.line(P,fill=(255,40,220),width=3)
im.save('scratch/ov.png')
