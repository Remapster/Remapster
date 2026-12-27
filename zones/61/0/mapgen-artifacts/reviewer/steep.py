# steep faces inside drawn floor with no drawn wall near: rise >=2.5 yalm within 4 px
import re,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
Image.MAX_IMAGE_PIXELS=None
B='./'
a=np.array(Image.open(B+'heightmap.island.webp'))[2::4,2::4]
h=-13.13+a[...,0].astype(float)*0.2612
h[a[...,3]==0]=np.nan
svg=open(B+'drawing.svg').read()
def shapes(p):
    for m in re.finditer(r'<path id="(%s-\d+)" class="([^"]+)"[^>]*? d="([^"]+)"'%p,svg):
        subs=[]
        for s in re.split('M',m[3])[1:]:
            n=[float(x) for x in re.findall(r'-?\d+\.?\d*',s)]
            subs.append((list(zip(n[::2],n[1::2])),'Z' in s))
        yield m[1],m[2],subs
fl=Image.new('L',(2048,2048));d=ImageDraw.Draw(fl)
for i,c,s in shapes('floor'):
    if 'paper' in c: continue
    for k,(p,z) in enumerate(s):
        if len(p)>2:d.polygon(p,fill=1 if k==0 else 0)
wl=Image.new('L',(2048,2048));d=ImageDraw.Draw(wl)
for pre in('wall','ledge'):
    for i,c,s in shapes(pre):
        for p,z in s:
            if len(p)>1:d.line(p+([p[0]] if z else []),fill=1)
F=np.array(fl)>0;W=np.array(wl)>0
dist=nd.distance_transform_edt(~W)
hi=nd.maximum_filter(np.nan_to_num(h,nan=-99),5);lo=nd.minimum_filter(np.nan_to_num(h,nan=99),5)
r=hi-lo
M=F&(dist>5)&(r>=3)&(r<60)
lab,n=nd.label(M,np.ones((3,3)))
out=[]
for k,s in enumerate(nd.find_objects(lab),1):
    m=lab[s]==k
    if m.sum()<15: continue
    out.append((int(m.sum()),s[1].start,s[0].start,s[1].stop,s[0].stop,round(float(np.median(r[s][m])),1)))
for o in sorted(out,reverse=True)[:60]:print('area %d box %d,%d-%d,%d rise %.1f'%o)
print(F.sum())
