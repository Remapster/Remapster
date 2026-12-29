import json,glob
from PIL import Image,ImageDraw
R=json.load(open('round.json'))['maps']
P=json.load(open('passages.json'))['passages']
off={int(m['map'].split('/')[1]):(m['world_to_px']['x'][1],m['world_to_px']['y'][1]) for m in R}
# zone px: world*1.6 + 960, 1000 ; shift = map px - off
boxes={}
import re
for i in off:
    g=json.load(open(f'maps/{i}/walkable.geojson'))
    xs=[];ys=[]
    def w(c):
        if isinstance(c[0],(int,float)): xs.append(c[0]);ys.append(c[1])
        else:
            for d in c: w(d)
    for f in g['features']: w(f['geometry']['coordinates'])
    boxes[i]=(min(xs),min(ys),max(xs),max(ys))
print(off);print(boxes)
json.dump(boxes,open('scratch/boxes.json','w'))
