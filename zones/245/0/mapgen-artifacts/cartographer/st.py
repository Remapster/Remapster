import json,math
d=json.load(open('walkable.geojson'))
f=[f for f in d['features'] if f['properties'].get('piece')==0][0]
r=f['geometry']['coordinates'];print(len(r),[len(x) for x in r])
import collections
# s-histogram of boundary length running along the axis
for name,ring in [('outer',r[0])]:
    h=collections.Counter()
    for (x0,y0),(x1,y1) in zip(ring,ring[1:]):
        L=math.hypot(x1-x0,y1-y0)
        if L==0: continue
        c=abs((x1-x0)*.5-(y1-y0)*.866)/L
        if c>.97:
            s=(x0+x1)/2*.866+(y0+y1)/2*.5; t=(x0+x1)/2*.5-(y0+y1)/2*.866
            if L>12: print('s %.1f t %.1f L %.0f'%(s,t,L),[round(v) for v in(x0,y0,x1,y1)])
