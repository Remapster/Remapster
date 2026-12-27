import json
from PIL import Image
def prof(m,l,pts):
    im=Image.open(f'maps/{m}/heightmap.{l}.webp'); j=json.load(open(f'maps/{m}/heightmap.{l}.json'))['height']
    out=[]
    for x,y in pts:
        p=im.getpixel((int(x*2),int(y*2))); out.append((x,y,round(j['min']+p[0]/255*(j['max']-j['min']),1),p))
    print(m); [print('  ',o) for o in out]
prof('1','halls',[(1056,y) for y in range(932,958,2)])
prof('2','citadel',[(x,864) for x in range(1120,1146,2)])
prof('16','caves',[(893-i*1.5,905+i*1.2) for i in range(18)])
prof('16','caves',[(1158+i*1.5,972+i*1.0) for i in range(18)])
