import json
from PIL import Image
# height range within 3 px of chamber centre, and at the 4 arms (13 px) : looks for posts
from itertools import product
R={1:[(832,960),(1216,960),(1024,896),(896,1024),(1152,1024),(768,1152),(832,1152),(896,1152),(1152,1152),(1216,1152),(1280,1152),(832,1280),(1216,1280),(960,1280),(1088,1280),(1024,1344)],
2:[(768,1024),(832,1088),(896,1152),(1024,1024),(960,1088),(1088,1088),(1024,1152),(1152,1152),(1216,1088),(1280,1024)],
3:[(896,768),(832,832),(1152,768),(1216,832),(1024,960),(960,1024),(1088,1024),(896,1216),(832,1280),(1152,1216),(1216,1280)],
4:[(960,864),(832,928),(1024,928),(1088,864),(1216,928),(960,1120),(1088,1120),(896,1184),(1152,1184),(960,1248),(1088,1248)]}
def cls(m):
    nf=json.load(open(f'maps/{m}/heightmap.halls.json'))['notfloor']; return nf
for m,L in R.items():
    nf=cls(m)
    for x,y in L:
        hit=[]
        for n in nf:
            xs=[p[0] for r in n['px'] for p in r]; ys=[p[1] for r in n['px'] for p in r]
            cx=(min(xs)+max(xs))/2; cy=(min(ys)+max(ys))/2
            if abs(cx-x)<18 and abs(cy-y)<18: hit.append((round(cx-x),round(cy-y),round(max(xs)-min(xs),1),n['h']))
        print(m,(x,y),len(hit),hit[:6])
