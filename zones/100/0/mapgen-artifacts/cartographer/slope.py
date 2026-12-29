# easiest way up each ridge: slope field from the smoothed height map, minimax path; plus walkable share under crest
import numpy as np, json, heapq, sys
sys.path.insert(0,'.')
from PIL import Image
from scipy import ndimage as nd
from shapely.geometry import shape, Point, box
from shapely.ops import unary_union
im=np.array(Image.open('heightmap.field.webp'))[...,0].astype(float)/255*131.1-13.1
W=unary_union([shape(f['geometry']).buffer(0) for f in json.load(open('walkable.geojson'))['features']])
R={'north':((972,1085,1045,1155),1120,(976,1016)),'east':((1070,1118,1146,1186),1152,(1090,1138)),'south':((994,1276,1080,1350),1312,(1006,1056))}
for sig in (2,3.2):
  for n,(b,yc,xr) in R.items():
    u0,v0,u1,v1=b; h=nd.gaussian_filter(im[v0*4:v1*4,u0*4:u1*4],sig)
    gy,gx=np.gradient(h,0.3125); s=np.degrees(np.arctan(np.hypot(gx,gy)))
    out=[]
    for side,row in (('N',0),('S',h.shape[0]-1)):
        d=np.full(h.shape,1e9); q=[]
        for x in range(h.shape[1]): d[row,x]=s[row,x]; q.append((s[row,x],row,x))
        heapq.heapify(q)
        while q:
            c,y,x=heapq.heappop(q)
            if c>d[y,x]: continue
            for dy,dx in ((0,1),(1,0),(0,-1),(-1,0),(1,1),(1,-1),(-1,1),(-1,-1)):
                Y,X=y+dy,x+dx
                if 0<=Y<h.shape[0] and 0<=X<h.shape[1]:
                    m=max(c,s[Y,X])
                    if m<d[Y,X]: d[Y,X]=m; heapq.heappush(q,(m,Y,X))
        r=(yc-v0)*4
        out.append((side,[(x,round(float(d[r,(x-u0)*4])),round(float(h[r,(x-u0)*4]),1)) for x in range(xr[0],xr[1]+1,4)]))
    print('sigma',sig,n); [print('  from',a,'(x, steepest on the easiest way, height)',o) for a,o in out]
for n,(b,yc,xr) in R.items():
    print(n,'crest walkable:',''.join('#' if W.contains(Point(x,yc)) else '.' for x in range(b[0],b[2])),'from x',b[0])
    for y in range(yc-20,yc+21,1): print(y,''.join('#' if W.contains(Point(x+.5,y+.5)) else '.' for x in range(b[0],b[2])))
