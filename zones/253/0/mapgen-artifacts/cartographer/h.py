import json
from PIL import Image
import numpy as np
from shapely.geometry import shape,Point
im=np.array(Image.open('heightmap.surface.webp')); print(im.shape,im.dtype)
s=im.shape[0]/2048
g=json.load(open('walkable.geojson'))
F=[(shape(f['geometry']),f['properties']) for f in g['features'] if f['geometry']['type'].endswith('olygon')]
print(F[0][1])
P={'w14':(1040,654),'w15':(1104,654),'w16':(1168,654),'w17':(1232,654),'w18':(1104,686),'w19':(1200,718),'w20':(1424,816),'w21':(1392,880),'w22':(1456,976),'w23':(1328,1136),'w24':(1328,1200),'p25':(580,1045),'p26':(650,1083),'p27':(645,1098),'p28':(891,1302),'p29':(842,1307),'p30':(885,1317),'p31':(854,1339),'p32':(805,1354),
'pocket':(1555,1015),'pocketS':(1530,1040),'F12':(785,1500),'F12b':(815,1487),'H8c':(1008,1080),'H8d':(1035,1105),'H8m':(1032,1000),'G9exit':(880,1090)}
for k,(x,y) in P.items():
  px=[tuple(int(v) for v in im[int((y+d)*s),int((x+e)*s)]) for d,e in((0,0),(2,0),(12,0))]
  print(k,(x,y),px,[(p.get('level'),{a:b for a,b in p.items() if a in('height','h','piece','id','z')}) for G,p in F if G.contains(Point(x,y))])
