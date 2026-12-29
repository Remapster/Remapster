import re
from PIL import Image,ImageDraw
s=open('views/walls-all.svg').read(); k=2.2; X,Y=650,720
im=Image.new('RGB',(int(690*k),int(620*k)),'white'); d=ImageDraw.Draw(im)
for m in re.finditer(r'<path ([^>]*)>',s):
    a=m[1]; pts=re.search(r' d="([^"]*)"',a)[1]; c='black' if 'built' in a else 'red'
    for sub in re.findall(r'M[^M]*',pts):
        n=[float(v) for v in re.findall(r'-?\d+\.?\d*',sub)]; p=[((x-X)*k,(y-Y)*k) for x,y in zip(n[::2],n[1::2])]
        if 'Z' in sub: p.append(p[0])
        d.line(p,fill=c,width=3)
im.save('views/w.png')
