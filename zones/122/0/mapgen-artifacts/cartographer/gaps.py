# height steps >1 yalm over at most 5 px (gaps without cells included), inside drawn floor, with no drawn line between
import json,re,subprocess,sys
import numpy as np
from PIL import Image, ImageDraw
S=sys.argv[1] if len(sys.argv)>1 else 'out/drawing.svg'
svg=open(S).read()
def paths():
    for m in re.finditer(r'<path ([^>]*)/>',svg):
        a=dict(re.findall(r'([\w-]+)="([^"]*)"',m[1]))
        subs=[[tuple(map(float,p)) for p in re.findall(r'(-?[\d.]+)[ ,](-?[\d.]+)',s)]+([] if 'Z' not in s else ['Z']) for s in a['d'].split('M') if s.strip()]
        yield a,subs
fl=Image.new('1',(2048,2048));ln=Image.new('1',(2048,2048));dl=ImageDraw.Draw(ln)
F=np.zeros((2048,2048),bool)
for a,subs in paths():
    L=a['data-layer']
    if L.startswith('floor'):
        acc=np.zeros((2048,2048),bool)
        for s in subs:
            p=[q for q in s if q!='Z'];im=Image.new('1',(2048,2048));ImageDraw.Draw(im).polygon(p,fill=1);acc^=np.array(im)
        F|=acc
    elif L in('walls',):
        for s in subs:
            p=[q for q in s if q!='Z']; p+= [p[0]] if 'Z' in s else []
            dl.line(p,fill=1,width=9)
W=np.array(ln)
for k in range(3):
    im=np.array(Image.open(f'heightmap.L{k}.webp')).astype(float); 
    if k==0: print(im.shape,im[1250,724],im[1270,724],im[1274,736])
    meta=json.load(open(f'heightmap.L{k}.json'))['height']
    ok=im[...,3]>0
    v=(im[...,0]*256+im[...,1])/65535 if im[...,1].std()>0 else im[...,0]/255
    H=np.where(ok,meta['min']+v*(meta['max']-meta['min']),np.nan)
    if k==0: print('check',H[1250,724],H[1270,724],H[1274,736])
    hit=np.zeros_like(F)
    for dy,dx in((0,1),(1,0),(1,1),(1,-1)):
        for n in(2,3,4,5):
            B=np.roll(H,(-dy*n,-dx*n),(0,1)); m=np.roll(W,(-dy*(n//2),-dx*(n//2)),(0,1))
            d=np.abs(H-B)>1.2*max(1,n*.3125*1.2)
            hit|=np.nan_to_num(d).astype(bool)&F&np.roll(F,(-dy*n,-dx*n),(0,1))&~m&~W
    # cluster
    seen=np.zeros_like(hit);ys,xs=np.nonzero(hit);out=[]
    for y,x in zip(ys,xs):
        if seen[y,x]: continue
        st=[(y,x)];seen[y,x]=1;c=[]
        while st:
            a,b=st.pop();c.append((a,b))
            for i in range(max(0,a-3),min(2048,a+4)):
                for j in range(max(0,b-3),min(2048,b+4)):
                    if hit[i,j] and not seen[i,j]: seen[i,j]=1;st.append((i,j))
        c=np.array(c);y0,x0=c.min(0);y1,x1=c.max(0)
        if max(y1-y0,x1-x0)<6: continue
        h=H[max(0,y0-3):y1+4,max(0,x0-3):x1+4]
        out.append((max(y1-y0,x1-x0),x0,y0,x1,y1,round(np.nanmin(h),1),round(np.nanmax(h),1)))
    print('L',k,len(out))
    for o in sorted(out,reverse=True)[:400]: print(*o)
