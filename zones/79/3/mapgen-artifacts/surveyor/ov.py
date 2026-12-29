import re
from PIL import Image,ImageDraw
im=Image.open('views/isle-depth-215-210-80.png').convert('RGB');d=ImageDraw.Draw(im)
f=lambda x,y:(34+(x/4-215)*15,34+(y/4-210)*15)
for m in re.finditer(r"<path [^>]*?data-h=\"([\d.]+)\"([^>]*?) d=\"([^\"]+)\"",open("scratch/w0.svg").read()):
    p=[f(float(a),float(b)) for a,b in re.findall(r'([\d.]+),([\d.]+)',m[3])]
    d.line(p,fill=(255,0,200) if "cliff" in m[2] else (255,60,0),width=4)
for b in ((256,224,272,240),(240,248,264,272)): d.rectangle([f(b[0]*4,b[1]*4),f(b[2]*4,b[3]*4)],outline=(0,255,0))
im.save('scratch/ov.png')
