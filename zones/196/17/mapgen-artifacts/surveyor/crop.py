import re,sys
from PIL import Image,ImageDraw
# overlay the traced lines of each svg on the tex view of box 197.5..297.5 x 205..305
bg=Image.open(sys.argv[1]).convert('RGB'); out=sys.argv[2]
def P(x,y): return (34+(x/4-197.5)*12, 34+(y/4-205)*12)
tiles=[]
for f in sys.argv[3:]:
    im=bg.copy(); d=ImageDraw.Draw(im)
    for p in re.findall(r' d="([^"]+)"',open(f).read()):
        pts=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',p)]
        if 'Z' in p: pts.append(pts[0])
        d.line([P(*q) for q in pts],fill=(255,0,255),width=3)
    tiles.append(im.crop((390,120,890,1160)))
w=Image.new('RGB',(500*len(tiles),1040))
for i,t in enumerate(tiles): w.paste(t,(500*i,0))
w.save(out)
