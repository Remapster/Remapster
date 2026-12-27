import json,math
from PIL import Image
import re
s=open('drawing.svg').read()
d=re.search(r'id="wall-7".*? d="([^"]+)"',s).group(1)
pts=[tuple(map(float,p.split(','))) for p in re.findall(r'[\d.]+,[\d.]+',d)]
def rad(a):
    ux,uy=math.cos(a),math.sin(a);best=None
    for (x1,y1),(x2,y2) in zip(pts,pts[1:]):
        ax,ay,bx,by=x1-1024,y1-1024,x2-1024,y2-1024
        dx,dy=bx-ax,by-ay;den=ux*dy-uy*dx
        if abs(den)<1e-9: continue
        t=(ax*dy-ay*dx)/den;u=(ax*uy-ay*ux)/den
        if t>0 and -1e-9<=u<=1+1e-9: best=t
    return best
for t in('turn2','turn5'):
    m=json.load(open(f'heightmap.{t}.json'));im=Image.open(f'heightmap.{t}.webp').convert('RGB')
    r0=m['height'];sz=im.size
    print(t,sz)
    for deg in range(0,360,15):
        a=math.radians(deg);R=rad(a);row=[]
        for r in range(42,62,2):
            p=im.getpixel((int((1024+r*math.cos(a))*sz[0]/2048),int((1024+r*math.sin(a))*sz[1]/2048)))[0]
            row.append('%6.1f'%(r0['min']+p/255*(r0['max']-r0['min'])))
        print(deg,'line r',R and round(R,1),' '.join(row))
print('r =',list(range(42,62,2)))
