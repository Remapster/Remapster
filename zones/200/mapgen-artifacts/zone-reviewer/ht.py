import json
from PIL import Image
for m,l,cols in [('1','halls',[('y',1056,range(928,960,2))]),('2','citadel',[('x',864,range(1110,1160,2)),('y',864,range(1220,1252,2))]),('16','caves',[('diag',0,range(0,30,2))])]:
    j=json.load(open(f'maps/{m}/heightmap.{l}.json')); print({k:v for k,v in j.items() if k not in('notfloor',)}.__repr__()[:900])
    im=Image.open(f'maps/{m}/heightmap.{l}.webp'); print(im.size,im.mode)
