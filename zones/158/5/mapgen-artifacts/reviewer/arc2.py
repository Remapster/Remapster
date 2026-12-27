import math
from PIL import Image
for t,lo,hi in (('turn-5',32.04,77.44),('turn-7',64.04,109.44)):
    im=Image.open(f'heightmap.{t}.webp').convert('RGB')
    for r in (28,36,42):
        runs=[];prev=None
        for i in range(0,3600):
            d=i/10; a=math.radians(d)
            v=im.getpixel((round(1024+r*math.cos(a)),round(1024+r*math.sin(a))))[0]
            if v!=prev: runs.append((d,v)); prev=v
        print(t,r,len(runs),[(d,round(lo+v*(hi-lo)/255,2)) for d,v in runs if 60<d<130])
