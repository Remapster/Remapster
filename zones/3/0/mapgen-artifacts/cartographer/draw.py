import re
m=lambda pts:[(2048-x,y) for x,y in pts]
d=lambda pts,z='':'M'+' L'.join(f'{x},{y}' for x,y in pts)+z
# west half; the ship is the same on both sides of x 1024
north=[(492,896),(696,896),(696,768),(719,708),(758,650),(806,598),(856,559),(913,523),(958,504),(1005,491)]
south=[(492,1050),(696,1050),(696,1331),(703,1389),(733,1446),(808,1513),(861,1540),(918,1554)]
prow=[(913,523),(938,490),(958,450),(974,425),(1005,415)]
tail=[(918,1554),(951,1564),(978,1582),(1005,1586)]
floor=north+m(north)[::-1]+m(south)+south[::-1]
def el(i,c,l,pts,x='',z=''): return f'<path id="{i}" class="{c}" data-layer="{l}"{x} d="{pts if isinstance(pts,str) else d(pts,z)}"/>'
W='rm-s-wall_built';F='rm-f-floor_built';U=' data-unreached="1"'
deck=[el('floor-1',F,'floor-L0',floor,z=' Z'),
 el('wall-t8e5c2',W,'walls',d(north+[(1043,491)])+' '+d(south+[(1130,1554)])),
 el('wall-te5148',W,'walls',d(m(north))+' '+d(m(south)))]
bow=[el('floor-2',F,'floor-L0',prow+m(prow)[::-1]+[(1090,504),(1043,491),(1005,491),(958,504)],z=' Z'),
 el('wall-1',W,'walls',prow+m(prow)[::-1],U),
 el('wall-3',W,'walls','M931,570 L931,516 M1117,570 L1117,516',U)]
stern=[el('floor-3',F,'floor-L0',tail+m(tail)[::-1],z=' Z'),
 el('wall-2',W,'walls',tail+m(tail)[::-1],U)]
cab=[el('floor-4','rm-s-room','interiors',[(931,570),(1117,570),(1117,862),(931,862)],U,' Z')]
s=open('out/drawing.svg').read()
s=s[:s.index('</defs>')+7]+'\n'
for i,n,e in (('deck','Deck',deck),('bow','Bow',bow),('stern','Stern',stern),('cabin','Cabin',cab)):
    s+=f'<g id="{i}" data-name="{n}">\n'+'\n'.join(e)+'\n</g>\n'
open('out/drawing.svg','w').write(s+'</svg>\n')
