import math
a={}
def add(g,s): a.setdefault(g,[]).append(s)
def st(i,x1,y1,x2,y2): add('broken-bridges',f'<line id="{i}" class="rm-s-stair" data-layer="stairs" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"/>')
for n,dx in (('stair-nw',0),('stair-ne',384)):
    for k,y in enumerate(range(907,953,5)):
        x2={907:945,912:952}.get(y,958)
        st(f'{n}-{k+1}',930+dx,y,x2+dx,y)
for k,y in enumerate(range(1222,1268,5)): st(f'stair-sw-{k+1}',940 if y==1267 else 930,y,958,y)
for k,(x,y) in enumerate(((1272,1266),(1277,1266),(1282,1267),(1287,1278),(1292,1281))): st(f'stair-se-{k+1}',x,y,x,1294)
cx,cy=752,960
for n,d in (('n',0),('ne',45),('e',90),('s',180),('sw',225),('w',270),('nw',315)):
    t=math.radians(d)
    r=lambda x,y:(round(cx+x*math.cos(t)-y*math.sin(t)),round(cy+x*math.sin(t)+y*math.cos(t)))
    p=' '.join('%d,%d'%r(*q) for q in((0,-102),(9,-88),(3,-80),(-3,-80),(-9,-88)))
    (x1,y1),(x2,y2)=r(0,-95),r(0,-84)
    add('round-end',f'<polygon id="leaf-{n}" class="rm-f-paper rm-s-building" data-layer="landmarks" points="{p}"/>')
    add('round-end',f'<line id="leaf-{n}-rib" class="rm-s-detail" data-layer="landmarks" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"/>')
def pil(g,i,x,y,s): add(g,f'<rect id="{i}" class="rm-f-paper rm-s-building" data-layer="landmarks" x="{x-s//2}" y="{y-s//2}" width="{s}" height="{s}"/>')
for n,x,y in(('nw-1',930,1010),('nw-2',958,1010),('sw-1',930,1166),('sw-2',958,1166),('n-1',1121,877),('n-2',1151,877),('se-1',1214,1266),('se-2',1214,1294)): pil('broken-bridges','arch-'+n,x,y,8)
pil('north-hall','pillar-nw',1057,880,12);pil('north-hall','pillar-ne',1215,880,12)
def stn(g,i,s,x,y,k=1,m=False):
    ax,ay,w,h={'tree':(22,50,44,52),'bush-3':(16,23,32,25)}[s]
    f=lambda v:('%.1f'%v).rstrip('0').rstrip('.')
    t=f' transform="translate({2*x} 0) scale(-1 1)"' if m else ''
    add(g,f'<use id="{i}" href="#rm-{s}" data-layer="decorations" x="{f(x-ax*k)}" y="{f(y-ay*k)}" width="{f(w*k)}" height="{f(h*k)}"{t}/>')
stn('east-hall','tree-1','tree',1228,1092)
stn('east-hall','tree-2','tree',1292,1108,1.06,True)
stn('south-hall','tree-3','tree',1148,1204,1,True)
stn('south-hall','tree-4','tree',1088,1236,.9)
stn('east-hall','bush-east','bush-3',1313,1117,.9)
stn('south-hall','bush-south','bush-3',1112,1251,.8,True)
import re
s=open('out/decor.svg').read()
for g,e in a.items():
    s=re.sub(rf'(<g id="{g}"[^>]*>\n).*?(</g>)',lambda m:m[1]+'\n'.join(e)+'\n'+m[2],s,flags=re.S)
open('out/decor.svg','w').write(s)
