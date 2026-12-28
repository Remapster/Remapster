import json
from PIL import Image
j=json.load(open('heightmap.cabins.json'));print(j)
im=Image.open('heightmap.cabins.webp').convert('RGB');print(im.size)
k=im.size[0]/2048
def run(name,pts):
    last=None;out=[]
    for p in pts:
        v=im.getpixel((int(p[0]*k),int(p[1]*k)))
        if v!=last: out.append((p,v));last=v
    print(name,out)
run('main',[(1024,y) for y in range(850,1070)])
run('bridge',[(1024,y) for y in range(670,810)])
run('w',[(x,830) for x in range(890,990)])
run('e',[(x,830) for x in range(1060,1150)])
run('cw',[(x,1440) for x in range(865,905)]);run('cw2',[(x,1530) for x in range(865,905)])
run('ce',[(x,1440) for x in range(1140,1185)]);run('ce2',[(x,1530) for x in range(1140,1185)])
run('dw',[(x,600) for x in range(865,915)]);run('de',[(x,600) for x in range(1130,1185)])
