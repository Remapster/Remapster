import re
from PIL import Image,ImageDraw
s=open('views/walls-all.svg').read()
im=Image.open('views/halls-tex-176-208-128.png').convert('RGB')
# picture: u176 at x34, 12.5 px per map unit (1600/128)
d=ImageDraw.Draw(im); n=0
f=lambda x,y:(34+(x/4-176)*12.5,34+(y/4-208)*12.5)
for p in re.findall(r'\sd="([^"]+)"',s):
    pts=[];cur=None;cmd=None
    t=re.findall(r'[A-Za-z]|-?[\d.]+',p);i=0
    while i<len(t):
        if t[i].isalpha():
            cmd=t[i];i+=1
            if cmd in 'Zz': pts.append(pts[0])
            continue
        if cmd in 'MLml': 
            x,y=float(t[i]),float(t[i+1]);i+=2
            if cmd.islower() and pts: x+=pts[-1][0];y+=pts[-1][1]
        elif cmd in 'Hh': x=float(t[i])+(pts[-1][0] if cmd=='h' else 0);y=pts[-1][1];i+=1
        elif cmd in 'Vv': y=float(t[i])+(pts[-1][1] if cmd=='v' else 0);x=pts[-1][0];i+=1
        else: print('cmd',cmd);break
        pts.append((x,y))
    if len(pts)>1: d.line([f(*q) for q in pts],fill=(255,0,200),width=4);n+=1
print(n,s[:600]); im.save('views/walls-zoom.png')
