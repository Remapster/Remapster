from PIL import Image,ImageDraw
import os
P=[(737,1504),(737,1465),(750,1443),(785,1443),(740,1535),(765,1565),(795,1572)]
W=Image.new('RGB',(1600,820))
import math
for i,(x,y) in enumerate(P):
    im=Image.open(f'views/top_{x},{y}.png').convert('RGB'); d=ImageDraw.Draw(im)
    k=400/math.tan(math.radians(60))/(8.5*1.6)
    for g in range(-20,21,1):
        for t,a in((x+g,0),(y+g,1)):
            if t%5==0:
                q=400+g*k
                d.line((q,0,q,800) if a==0 else (0,q,800,q),fill=(255,60,60) if t%10==0 else (255,190,120),width=2)
                if t%10==0: d.text((q+4,4) if a==0 else (4,q+4),str(t),fill=(0,0,255),font_size=36)
    W.paste(im.resize((400,400)),((i%4)*400,(i//4)*410))
W.save('views/top.png')
