import re
M=lambda P:[(2048-x,y) for x,y in P]
V=lambda P:[(x,1984-y) for x,y in P]
s=lambda P:' '.join('%d,%d'%p for p in P)
# west side, north to south; the east side is its mirror at x 1024
outer=[(1024,463),(1011,465),(998,470),(988,478),(980,489),(975,501),(973,514),(973,602),(975,617),(983,630)]
fan=[(983,630),(989,641),(1000,649),(1015,653)]
isle=[(1024,480),(1014,482),(1005,486),(997,493),(992,502),(990,514),(992,526),(996,536),(996,554),(1003,566),(1003,605),(998,616),(983,630)]
way1=(1015,653),(1015,804); hid1=(1015,804),(1015,852)
mid=[(1005,846),(1005,866),(1011,884),(1011,939),(1003,952),(1003,970),(997,978),(994,988),(994,996),(997,1006),(1003,1014),(1003,1032),(1011,1045),(1011,1100),(1005,1118),(1005,1138)]
gside=[(1005,846),(1002,836),(1001,822),(996,816),(992,806),(986,800)]
front=[(1005,846),(1015,852),(1024,855),(1033,852),(1043,846)]; north=[(986,800),(998,800),(1015,804),(1024,806),(1033,804),(1050,800),(1062,800)]
hall=[(1015,1180),(1015,1196),(1001,1204),(1001,1644),(1014,1644)]
def poly(i,l,c,P,extra=''): return f'<polygon id="{i}" class="rm-f-{c}" data-layer="{l}" {extra}points="{s(P)}"/>'
def w(i,P,l='walls',c='wall_built'): return f'<polyline id="{i}" class="rm-s-{c}" data-layer="{l}" points="{s(P)}"/>'
def g(i,n,*e): return f'<g id="{i}" data-name="{n}">\n'+'\n'.join(e)+'\n</g>'
west=isle+fan[1:]+[(1015,852),(1005,846)]+mid[1:]+[(1015,1132)]+hall
bar=gside[::-1]+front[1:-1]+M(gside)+north[::-1][1:-1]
import math
dais=[(1017,548),(1017,535)]+[(round(1024+22*math.sin(a)),round(514-22*math.cos(a))) for a in [math.radians(180+d) for d in range(40,321,20)]]+[(1031,535),(1031,548)]
ped=[(1017,966),(1017,953),(1031,953),(1031,966)]
out=[
g('hall','Hall of the Gods',
 poly('floor-1','floor-L0','floor_built',west+M(west)[::-1][:-1]),
 poly('floor-2','context','floor_built',[(1014,1644),(1034,1644),(1034,1704),(1014,1704)],'data-covered="no" '),
 w('wall-td5997',hall),w('wall-t168a4',M(hall)),
 w('wall-tb6b8d',mid),w('wall-t03f29',M(mid)),
 w('ledge-901',ped),w('ledge-902',V(ped)),
 w('wall-t80144',way1),w('wall-tf133a',M(way1))),
g('shrine','Shrine',
 w('wall-tec1c8',outer+fan[1:]),w('wall-901',M(outer+fan[1:])),
 w('wall-tbea50',isle),w('wall-902',M(isle)),
 w('ledge-tee742',dais)),
]
for n,f,k,name in(('north',lambda P:P,'1','North gate'),('south',V,'2','South gate')):
  a=[(986,800),(986,712)]
  out.append(g(n+'-gate',name,
   poly(f'floor-1{k}','floor-L1','floor_built',f(bar)),
   w(f'wall-91{k}',f(gside+a[1:])),w(f'wall-92{k}',f(M(gside+a[1:]))),
   w(f'wall-93{k}',f(front)),w(f'wall-94{k}',f(north[2:-2])),w(f'wall-97{k}',f(north[:3])),w(f'wall-98{k}',f(north[-3:])),
   w(f'wall-95{k}',f(hid1),'walls-hidden'),w(f'wall-96{k}',f(M(hid1)),'walls-hidden')))
src=open('drawing.svg').read()
open('out/drawing.svg','w').write(src.replace('</svg>','\n'.join(out)+'\n</svg>'))
