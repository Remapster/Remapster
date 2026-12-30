import re,sys
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
S=6;X,Y,W,H=640,955,560,460
for f in ('scratch/before.svg','out/drawing.svg'):
    s=open(f).read(); im=Image.new('L',(W*S,H*S),0);d=ImageDraw.Draw(im)
    def subs(p): return [[((float(a)-X)*S,(float(b)-Y)*S) for a,b in re.findall(r'(-?[\d.]+),(-?[\d.]+)',q)] for q in p.split('M')[1:]]
    m=re.search(r'id="floor-14".*?d="([^"]+)"',s); ps=subs(m[1]); d.polygon(ps[0],fill=1)
    for q in ps[1:]: d.polygon(q,fill=0)
    fl=np.array(im).copy()
    w=Image.new('L',im.size,1);d=ImageDraw.Draw(w)
    for p,z in re.findall(r'data-layer="walls"[^>]*? d="([^"]+)"()',s):
        for q in subs(p):
            if 'Z' in p and len(q)>2:q=q+[q[0]]
            d.line(q,fill=0)
    dist=nd.distance_transform_edt(np.array(w))/S
    for free in (0.8,1.5,2.5,3,3.5,4.5,6):
        l,n=nd.label((dist>1.5+free/2)&(fl>0)); out=[]
        for i,o in enumerate(nd.find_objects(l),1):
            a=(l[o]==i).sum()[path]
            if a>25: out.append((round(a),[round(v/S+b) for v,b in ((o[1].start,X),(o[0].start,Y),(o[1].stop,X),(o[0].stop,Y))]))
        print(f,'free',free,sorted(out,reverse=True))
