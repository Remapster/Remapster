import json
from PIL import Image
j=json.load(open('heightmap.caves.json')); print({k:j[k] for k in j if k not in('notfloor',)}.keys())
im=Image.open('heightmap.caves.webp'); print(im.size,im.mode)
for n,x,y in [('west tunnel',776,960),('west exit',704,890),('west cave',900,895),('round',1165,1140),('S way',1089,1240),('S way end',1089,1275),('S mouth',1106,1190),('E tunnel',1270,1216),('E tunnel2',1330,1195),('E exit',1343,1155),('N link',1090,1010),('wide cave',1330,960),('N nook',1345,875),('to 160/8',1340,1050),('p end',1285,1088),('p mid',1318,1070)]:
    r=im.getpixel((x,y)); print(n,r, round(-23.95+(r[0]*256+r[1])/65535*88.3,1) if len(r)>1 else r)
