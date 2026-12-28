import re,numpy as np
from scipy import ndimage as N
from PIL import Image,ImageDraw
m=np.load('scratch/m.npz');u=np.where(m['vu'],m['hu'],np.nan)
s=open('out/drawing.svg').read()
ink=Image.new('L',(4096,4096));d=ImageDraw.Draw(ink);fl=Image.new('L',(4096,4096));e=ImageDraw.Draw(fl)
def P(x): return [[tuple(2*float(v) for v in p.split(',')) for p in re.findall(r'[-\d.]+,[-\d.]+',q)] for q in x.split('M')[1:]]
for t in re.findall(r'<path [^>]*>',s):
    q=P(re.search(r' d="([^"]*)"',t)[1])
    if 'data-layer="walls' in t:
        for r in q:d.line(r+([r[0]] if 'Z"' in t else []),fill=255,width=1)
    if 'id="floor-1"' in t:
        a=np.zeros((4096,4096),bool)
        for r in q:
            i=Image.new('L',(4096,4096));ImageDraw.Draw(i).polygon(r,fill=1);a^=np.array(i)>0
dist=N.distance_transform_edt(np.array(ink)==0)/2
v=np.nan_to_num(u,nan=-99);hi=N.maximum_filter(np.where(v>-90,v,-99),9);lo=N.minimum_filter(np.where(v>-90,v,99),9)
sr=N.maximum_filter(v,3)-N.minimum_filter(v,3)
S=(sr>.95)&(sr<40)&(hi-lo>1.7)&a&(dist>2.6)
S=N.binary_closing(S,iterations=2);l,n=N.label(S,np.ones((3,3)));out=[]
for i,o in enumerate(N.find_objects(l),1):
    h,w=(o[0].stop-o[0].start)/2,(o[1].stop-o[1].start)/2
    if max(h,w)<3.5: continue
    k=l[o]==i;out.append((round(float((hi-lo)[o][k].max()),1),round(max(h,w)),[o[1].start//2,o[0].start//2,o[1].stop//2,o[0].stop//2]))
for x in sorted(out,key=lambda x:-x[0]*x[1]): print(x)
