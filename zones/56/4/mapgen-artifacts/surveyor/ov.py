import re
from PIL import Image,ImageDraw,ImageEnhance
s=open('views/walls-all.svg').read()
for t in('upper','lower'):
    im=Image.open('views/%s-tex-177.5-185-175.png'%t).convert('RGB')
    im=im.point(lambda v:min(255,int(v*2.6)))
    d=ImageDraw.Draw(im)
    for p in re.findall(r'<path[^>]*>',s):
        tr=re.search('data-trace="(\w+)"',p).group(1); al=re.search('data-also="([^"]+)"',p)
        if t!=tr and not(al and t in al.group(1)):continue
        for sub in re.search(' d="([^"]+)"',p).group(1).split('M')[1:]:
            n=[float(x) for x in re.findall(r'-?[\d.]+',sub)]
            P=[(34+(x/4-177.5)*8,34+(y/4-185)*8) for x,y in zip(n[::2],n[1::2])]
            if 'Z' in sub or 'z' in sub:P.append(P[0])
            d.line(P,fill=(230,0,200) if tr==t and not al else (0,90,255),width=3)
    im.crop((230,90,1220,1380)).save('views/ov-%s.png'%t)
