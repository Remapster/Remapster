import re
from PIL import Image, ImageDraw
im=Image.open('views/main-tex-215-195-83.png').convert('RGB')
W=im.size[0]; print(W)
out=Image.new('RGB',(2520,1328),'white')
for i,f in enumerate(['scratch/walls-before.svg','views/walls-main.svg']):
    c=Image.new('RGB',(1260,1328),'white');d=ImageDraw.Draw(c)
    s=open(f).read()
    for p in re.findall(r' d="([^"]+)"',s):
        n=[float(x) for x in re.findall(r'-?\d+\.?\d*',p)]
        pts=[((x/4-225)*20,(y/4-195)*16+0) for x,y in zip(n[::2],n[1::2])]
        pts=[((x)*0.8,y) for x,y in pts]
        d.line(pts,fill=(160,0,120),width=3)
    out.paste(c,(i*1260,0))
out.save('views/wcmp.png')
