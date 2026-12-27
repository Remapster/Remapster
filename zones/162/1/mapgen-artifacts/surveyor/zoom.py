import re,sys
from PIL import Image,ImageDraw
im=Image.open('walkable.floor-L0.png').convert('RGBA'); bg=Image.new('RGBA',im.size,'white'); bg.alpha_composite(im)
x0,y0,x1,y1=880,770,1300,1340;k=3
c=bg.crop((x0,y0,x1,y1)).resize(((x1-x0)*k,(y1-y0)*k)).convert('RGB'); d=ImageDraw.Draw(c)
for l in open('views/walls-all.svg'):
    m=re.search(r' d="([^"]+)"',l)
    if m and 'data-trace="'+sys.argv[1]+'"' in l:
        for s in m[1].split('M')[1:]:
            p=[tuple(map(float,q.split(','))) for q in re.findall(r'[-\d.]+,[-\d.]+',s)]
            d.line([((a-x0)*k,(b-y0)*k) for a,b in p],fill='magenta',width=4)
c.save(sys.argv[2])
