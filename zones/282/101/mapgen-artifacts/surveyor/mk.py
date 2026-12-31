import json
from PIL import Image
import numpy as np
im=np.asarray(Image.open('views/arena-cover-0-0-512.png').convert('RGB')).astype(int)
g=(im[...,1]>150)&(im[...,0]<90)
S=1200/512; O=34.5
def green(x,y): return g[int(O+y*S),int(O+x*S)]
rows=[]
for v0 in range(152,392,12):
    v1=min(v0+12,390)
    # widest run of columns around x=250 holding green or island/rocks: use rim = first run of red/white seen from outside
    xs=[]
    for u in range(112,400):
        if all(green(u+.5,v) for v in range(v0,v1,2)): xs.append(u)
    if xs: rows.append([xs[0],v0,xs[-1]+1,v1])
print(rows)
ex=[[265,157,329,186],[176,157,215,191],[139,266,170,299],[303,182,336,211],[210,174,234,200],[192,198,210,214],[342,191,361,207],[236,175,248,185]]
t=[{"source":"main","level":0,"box":r} for r in rows]
rim=["0:%d"%i for i in range(9,20)]
d={"format":"remapster-trim/2","trims":[
 {"name":"arena","why":"the arena as people see it: the lake, the island, the rocks and the cliffs round it. Its target is the floor inside the cliffs; the floor data under the cliffs and the large rocks is in lakebed",
  "target":t,"exclude":[{"source":"main","box":b} for b in ex],"ops":[]},
 {"name":"lakebed","why":"the flat floor data that runs on under the cliffs and the rocks, for the record: the rim to draw is in arena",
  "target":[{"source":"main","level":0}],
  "ops":[{"op":"drop","ids":rim,"why":"the cliffs round the lake (eka1_sum03 to eka1_sum12): the floor data runs on under them"},
         {"op":"drop","ids":["0:95","0:96","0:97"],"why":"the large rocks in the lake (eka1_ro03a to c): the floor data runs on under them"},
         {"op":"drop","ids":["0:98","0:204","0:205","0:206"],"why":"the four pairs of small rocks (eka1_ro03d): floor nobody reaches lies under them"}]}]}
json.dump(d,open('out/trim.json','w'),indent=1)
