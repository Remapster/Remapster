# walkable-height profile across the bays: map 17 north bay vs map 15 cavern bays
from PIL import Image
import numpy as np, json
for m,x,ys in [(17,984,range(855,874)),(17,922,None),(15,1180,range(728,748)),(15,1186,range(728,748)),(15,800,range(662,684)),(15,1192,range(852,874))]:
    a=np.array(Image.open(f'maps/{m}/heightmap.mine.webp')).astype(int)
    j=json.load(open(f'maps/{m}/heightmap.mine.json'))
    lo=j['height']['min']; st=j['range']['yalm_per_step']
    f=lambda x,y:(round(lo+a[int(y*2),int(x*2),0]*st,1) if a[int(y*2),int(x*2),3] else None)
    if ys is None: print(m,'y938 row',[f(xx,936) for xx in range(918,940)])
    else: print(m,x,[f(x,y) for y in ys])
