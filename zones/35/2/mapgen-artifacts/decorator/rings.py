import re,json
p='out/decor.svg'; s=open(p).read(); ids=[]
def f(m):
    i,x,y=m[1],int(m[2]),int(m[3]); ids.append(i)
    dx,dy={'w':(1,0),'e':(-1,0),'n':(0,1),'s':(0,-1),'l':(0,1)}[i[-1] if i!='central-machine' else 'l']  # towards the ramp
    a=(x+4*dx-4*dy, y+4*dy+4*dx); b=(x+4*dx+4*dy, y+4*dy-4*dx)
    return f'<path id="{i}" data-layer="landmarks" class="rm-s-building" d="M{a[0]},{a[1]} A6,6 0 1 1 {b[0]},{b[1]}"/>'
s=re.sub(r'<circle id="([\w-]*machine[\w-]*)"[^>]*cx="(\d+)" cy="(\d+)"[^>]*/>',f,s)
open(p,'w').write(s); print(len(ids),ids)
json.dump([{"id":"F002","reply":"fixed","text":"All eleven rings have lost their fill, so the floor shows inside. The ring at (1024, 1088) is open at its south side, where the ramp comes up. I opened the ten rings in the hexagons as well, each on the side of its ramp, since the 3D view shows the same ramp with two railings leading onto the ring there. The legs are as they were.","changed":ids}],open('out/replies.json','w'),indent=1)
