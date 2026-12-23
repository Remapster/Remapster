import re
from PIL import Image,ImageDraw
s=open('views/walls-all.svg').read()
for l in ('gallery','garden'):
    im=Image.open(f'views/{l}-tex-230-201-92.png').convert('RGB'); d=ImageDraw.Draw(im)
    # axis: u=240 at x164, 104.3px per 8 mu ; v=208 at y125
    f=lambda x,y:(34+(x/4-230)*1200/92, 34+(y/4-201)*1200/92)
    n=0
    for p in re.findall(r'<path [^>]*>',s):
        a=re.search(r'data-trace="([^"]*)"',p); b=re.search(r'data-also="([^"]*)"',p)
        if not ((a and a[1]==l) or (b and l in b[1])): continue
        pts=[]; n+=1
        for m in re.findall(r'(-?[\d.]+),(-?[\d.]+)',re.search(r' d="([^"]*)"',p)[1]): pts.append(f(float(m[0]),float(m[1])))
        d.line(pts,fill=(255,0,255),width=3)
    print(l,n); im.crop((130,280,1190,980)).resize((1590,1050)).save(f'views/ov-{l}.png')
