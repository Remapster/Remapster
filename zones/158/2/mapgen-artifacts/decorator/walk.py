import json,math,collections
g=json.load(open('walkable.geojson'))
print(collections.Counter(tuple(sorted(f['properties'].items(),key=str))[:4] if 0 else f['geometry']['type'] for f in g['features']))
for f in g['features'][:3]: print(f['properties'])
from PIL import Image
import numpy as np
ha=np.array(Image.open('heightmap.hall.webp'))[:,:,0].astype(float); up=np.array(Image.open('heightmap.upper.webp'))[:,:,0].astype(float)
# plateau lengths and jumps, in yalm, along r=48 at 0.25 deg
for n,cx,cy,a,s,e,k,lo in(('ne',1216,832,up,205,440,.1678,153.74),('sw',832,1216,ha,185,268,.1902,148.04),('se',1216,1216,ha,5,175,.1902,148.04)):
  v=[a[int(cy+48*math.sin(math.radians(d/4))),int(cx+48*math.cos(math.radians(d/4)))]for d in range(s*4,e*4)]
  runs=[];st=0
  for i in range(1,len(v)+1):
    if i==len(v) or v[i]!=v[st]: runs.append((s+st/4,round((i-st)/4,2),round(lo+v[st]*k,2)));st=i
  print(n,len(runs),runs)
