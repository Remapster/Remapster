import re
p='out/drawing.svg'; t=open('scratch/orig.svg').read()
def d(i): return re.search(rf'<path id="{i}"[^>]* d="([^"]+)"',t)[1]
def setd(i,new):
    global t
    old=d(i); t,n=re.subn(rf'(<path id="{i}"[^>]* d=")[^"]+',lambda m:m[1]+new,t); assert n==1
def rm(i):
    global t
    t,n=re.subn(rf'<path id="{i}"[^>]*/>\n?','',t); assert n==1,i
for i in (69,141,208,288,308,311,314,317,320,323,369): rm(f'floor-{i}')
for i in (307,310,313,316,319,322): setd(f'wall-{i}',d(f'wall-{i}')+' Z')
def addpt(i,pt,start): # wall on to the other side of the mouth
    o=d(i); setd(i,f'M{pt} L{o[1:]}' if start else f'{o} L{pt}')
addpt('wall-344','1015,1081',1)
addpt('wall-68','1289,1073',1)
addpt('wall-139','1190,770',0)
addpt('wall-206','864,765',0)
addpt('wall-286','759,1073',0)
addpt('wall-364','938,1111',1); addpt('wall-350','1110,1111',1)
addpt('wall-421','957,1330',1); addpt('wall-397','1091,1330',1)
for i in (367,368,353,354,402,403,426,427): rm(f'wall-{i}')
for a,b in ((23,24),(47,48),(95,96),(119,120),(167,168),(191,192),(242,243),(266,267)):
    e=[]
    for i in (a,b):
        q=[tuple(map(int,s.split(','))) for s in re.findall(r'-?\d+,-?\d+',d(f'wall-{i}'))]
        (x0,y0),(x1,y1)=q; L=((x1-x0)**2+(y1-y0)**2)**.5
        e.append((x0,y0,round(x0+(x1-x0)*7/L),round(y0+(y1-y0)*7/L)))
    (x0,y0,x1,y1),(u0,v0,u1,v1)=e
    setd(f'wall-{a}',f'M{x0},{y0} L{x1},{y1}'); setd(f'wall-{b}',f'M{u0},{v0} L{u1},{v1}')
    n=500+a
    assert f'id="wall-{n}"' not in t
    m=re.search(rf'<path id="wall-{b}"[^>]*/>',t)
    t=t[:m.end()]+f'\n<path id="wall-{n}" data-layer="walls-hidden" class="rm-s-wall_built" d="M{x1},{y1} L{u1},{v1}"/>'+t[m.end():]
open(p,'w').write(t)
