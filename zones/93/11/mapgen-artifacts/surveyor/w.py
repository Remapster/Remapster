import re
from PIL import Image,ImageDraw
s=open("views/walls-all.svg").read()
print(len(s)); print(s[:600])
im=Image.open("views/cave-tex-222-220-72.png").convert("RGB")
# picture: map u 224 at x=67.5, 16.667 px per unit
f=lambda x,y:(67.5+(x/4-224)*16.667,101+(y/4-224)*16.667)
d=ImageDraw.Draw(im)
for p in re.findall(r'<path[^>]*?\sd="([^"]+)"',s):
    n=[float(v) for v in re.findall(r'-?\d+\.?\d*',p)]
    q=list(zip(n[::2],n[1::2])); print(p[:90],set(re.findall('[A-Za-z]',p)))
    d.line([f(*a) for a in q],fill=(255,0,200),width=4)
for p in re.findall(r'points="([^"]+)"',s):
    n=[float(v) for v in re.findall(r'-?\d+\.?\d*',p)]
    d.line([f(*a) for a in zip(n[::2],n[1::2])],fill=(255,0,200),width=4)
im.save("scratch/w.png")
