import sys,re,subprocess
from PIL import Image,ImageDraw
bg=Image.open('views/tower-tex-135-175-50.png').convert('RGB')
# axes: u136 at x58, 8 units per 192 px; v176 at y58
f=lambda x,y:(58+(x/4-136)*24,58+(y/4-176)*24)
fs=sys.argv[1:]
out=Image.new('RGB',(900*len(fs),480))
for i,p in enumerate(fs):
    im=bg.copy();d=ImageDraw.Draw(im)
    for m in re.findall(r' d="([^"]+)"',open(p).read()):
        pts=[f(*map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',m)]
        d.line(pts,fill=(224,0,192),width=5)
    out.paste(im.crop((230,430,1130,840)),(900*i,0))
out.save('scratch/walls-crop.png')
