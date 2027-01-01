import sys,re
sys.path.insert(0,'.')
import numpy as np, ximap
from PIL import Image,ImageDraw
import measure
# usage: look.py out x0 y0 x1 y1 zoom [svg]
out,x0,y0,x1,y1,z=sys.argv[1],*map(int,sys.argv[2:7])
def tex(name):
    s=measure.sidecar(name); k=s['size'][0]/2048
    a=ximap.read_window('.',name,int(x0*k),int(y0*k),int((x1-x0)*k),int((y1-y0)*k),s)
    im=Image.fromarray(a.astype('uint8')); bg=Image.new('RGBA',im.size,'white'); bg.alpha_composite(im.convert('RGBA'))
    return bg.convert('RGB').resize(((x1-x0)*z,(y1-y0)*z))
im=tex('texturemap.full'); d=ImageDraw.Draw(im)
if len(sys.argv)>7:
    t=open(sys.argv[7]).read()
    for m in re.finditer(r'<path id="([^"]+)"[^>]*? d="([^"]+)"',t):
        for r in re.findall(r'M[^M]+',m[2]):
            p=[((float(a)-x0)*z,(float(b)-y0)*z) for a,b in re.findall(r'(-?[\d.]+),(-?[\d.]+)',r)]
            if 'Z' in r:p.append(p[0])
            d.line(p,fill='red' if 'wall' in m[1] else 'cyan',width=2)
for x in range(x0//32*32,x1,32): d.text(((x-x0)*z,0),str(x),fill='magenta')
for y in range(y0//32*32,y1,32): d.text((0,(y-y0)*z),str(y),fill='magenta')
im.save(out)
