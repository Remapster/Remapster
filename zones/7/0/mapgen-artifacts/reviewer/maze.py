import re,json,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
S=4;X0,Y0,X1,Y1=540,760,1540,1340
a=np.array(Image.open('heightmap.land.webp').crop((X0*S,Y0*S,X1*S,Y1*S))).astype(float)
al=a[:,:,3]>0; h=a[:,:,0]/3-42.58
h2=np.where(al,h,999)
g=nd.percentile_filter(h2[::4,::4],8,size=31); g=np.where(g>900,np.nan,g)
g=np.kron(g,np.ones((4,4)))
r=h-g; r[~al]=99
s=open('drawing.svg').read()
tags=re.findall(r'<path[^>]*>',s)
ly={}
fl=Image.new('1',(4000,2320));
def subs(t):
    d=re.search(r'\sd="([^"]+)"',t).group(1); o=[]
    for q in re.split('[Mm]',d)[1:]:
        v=[float(z) for z in re.findall(r'-?\d+\.?\d*',q)]
        o.append([((x-X0)*S,(y-Y0)*S) for x,y in zip(v[::2],v[1::2])])
    return o
acc=np.zeros((2320,4000),bool); wl=Image.new('1',(4000,2320)); wd=ImageDraw.Draw(wl); thin=Image.new('1',(4000,2320));td=ImageDraw.Draw(thin)
for t in tags:
    i=re.search(r'\bid="([^"]+)"',t); i=i.group(1) if i else ''
    if i.startswith('floor'):
        one=np.zeros_like(acc)
        for p in subs(t):
            if len(p)>2:
                m=Image.new('1',(4000,2320)); ImageDraw.Draw(m).polygon(p,fill=1); one^=np.array(m)
        acc|=one
    elif i.startswith(('wall','ledge')):
        c='Z' in t or 'z' in re.search(r'\sd="([^"]+)"',t).group(1)
        for p in subs(t):
            if len(p)>1:
                q=p+[p[0]] if c else p
                wd.line(q,fill=1,width=10); td.line(q,fill=1,width=3)
np.savez_compressed('scratch/m.npz',r=r,h=h,acc=acc,w=np.array(wl),t=np.array(thin),al=al)
print([ (l,s.count(l)) for l in set(re.findall(r'data-layer="[^"]+"',s))])
gr=(r<1.0)
# ground not drawn as floor
for name,m in(('GROUND not floor',gr&~acc),('FLOOR but high',acc&(r>4)&al)):
    m=nd.binary_opening(m,iterations=4); L,n=nd.label(m); z=nd.sum(m,L,range(1,n+1)); 
    print(name,sorted([(round(z[k]/16),round((o[1].start+o[1].stop)/8+X0),round((o[0].start+o[0].stop)/8+Y0),(o[1].stop-o[1].start)//4,(o[0].stop-o[0].start)//4) for k,o in enumerate(nd.find_objects(L)) if z[k]>16*8],reverse=True)[:60])
