import json,numpy as np
from PIL import Image
def H(t):
    a=np.asarray(Image.open(f'heightmap.{t}.webp').convert('RGBA')).astype(float); m=json.load(open(f'heightmap.{t}.json'))
    return a,m
for t in('upper','lower'):
    a,m=H(t); print(t,a.shape,{k:v for k,v in m.items() if k!='notfloor'})
    lo,hi=m['height']['min'],m['height']['max']
    v=(a[...,0]*256+a[...,1])/65535 if 0 else a[...,0]/255
    h=lo+v*(hi-lo)
    n=a.shape[0]/2048
    def p(name,pts): print(name,[(k,round(h[int(y*n),int(x*n)],1)) for k,x,y in pts])
    p('W ramp',[(y,408,y) for y in range(620,1375,8)])
    p('E ramp',[(y,1640,y) for y in range(620,1375,8)])
    p('W foot',[(x,x,1322) for x in range(400,866,8)])
    p('E foot',[(x,x,1340) for x in range(1182,1660,8)])
    p('se x',[(x,x,1428) for x in range(1300,1587,6)])
    p('se y',[(y,1552,y) for y in range(1254,1460,5)])
    p('dais',[(y,1024,y) for y in range(1436,1500,2)])
