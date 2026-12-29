import json,sys
from PIL import Image
for m,l in((1,'halls'),(2,'halls'),(3,'halls'),(4,'halls'),(5,'arena')):
    d=json.load(open(f'maps/{m}/heightmap.{l}.json')); im=Image.open(f'maps/{m}/heightmap.{l}.webp')
    print(m,im.mode,im.size,{k:v for k,v in d.items() if k not in('notfloor','coverage')} if m==1 else d['height'])
    lo,hi=d['height']['min'],d['height']['max']
    pts={1:[(1004,1066),(1000,1062),(1024,1040),(1020,1216),(1015,1216),(1024,1216),(1000,1216),(1024,896),(1017,896),(1024,888),(1012,888)],2:[(885,877),(896,850),(896,1024),(888,1024),(880,1024)],3:[(1004,746),(1024,730),(896,896),(888,896),(832,1152),(960,1280),(880,896)],4:[(1024,1056),(1015,1056),(1005,1050),(832,1184)],5:[(960,1120),(951,1120),(940,1104),(1024,1184),(981,1013),(1067,1013),(1010,1013),(1024,970)]}[m]
    s=im.size[0]/2048
    for x,y in pts:
        p=im.getpixel((int(x*s),int(y*s))); print(' ',(x,y),p)
