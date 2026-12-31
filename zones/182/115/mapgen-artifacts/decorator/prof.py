from PIL import Image
im=Image.open('heightmap.ruins.webp').convert('RGBA'); print(im.size)
import json
def v(x,y): return im.getpixel((x,y))
def prof(name,pts):
    out=[];last=None
    for x,y in pts:
        p=v(x,y)
        if p!=last: out.append(f"{x if name[0]=='h' else y}:{p[:3]}{p[3]}"); last=p
    print(name,len(out),' '.join(out))
prof('v F7',[(784,y) for y in range(735,1000)])
prof('v G10',[(912,y) for y in range(1120,1380)])
prof('v H10',[(1040,y) for y in range(1120,1380)])
prof('v H7',[(1040,y) for y in range(870,1000)])
prof('v I7',[(1168,y) for y in range(735,1000)])
prof('h K5',[(x,608) for x in range(1295,1416)])
prof('v G13',[(912,y) for y in range(1505,1625)])
prof('h I12',[(x,1504) for x in range(1040,1124)])
