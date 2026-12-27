import re,sys
from PIL import Image,ImageDraw
# draw wall lines of one hall, px box 688..948 x 1456..1616
svg=open(sys.argv[2]).read()
W=6;x0,y0,x1,y1=688,1456,948,1616
im=Image.new('RGB',((x1-x0)*W,(y1-y0)*W),'white');d=ImageDraw.Draw(im)
n=0
for p in re.findall(r'<path [^>]*? d="([^"]+)"',svg):
    for sub in p.split('M')[1:]:
        v=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',sub)]
        if 'Z' in sub and v: v.append(v[0])
        d.line([((x-x0)*W,(y-y0)*W) for x,y in v],fill='#a0208a',width=5); n+=1
print(n);im.save(sys.argv[1])
