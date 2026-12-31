import math,re
CX,CY=1359.5,1024.5
def ring(r,a0,a1,n):
    return [(round(CX+r*math.cos(math.radians(a0+(a1-a0)*i/n))),round(CY+r*math.sin(math.radians(a0+(a1-a0)*i/n)))) for i in range(n+1)]
m=lambda ps:[(x,2049-y) for x,y in ps]
d=lambda ps,z='':'M'+' L'.join(f'{x},{y}' for x,y in ps)+z
a=math.degrees(math.asin(115.5/208))
rim=ring(208,-180+a,180-a,40)
rim[0]=(rim[0][0],909); rim[-1]=(rim[0][0],1140)
mid=ring(93,0,360,36)[:-1]
plat=[(707,933),(717,924),(803,881),(891,881),(975,924),(1063,924),(1118,909),rim[0]]
W=[(707,998)]+plat
ter=[(707,960),(766,962),(787,966),(800,975),(914,975)]
floor=[(515,998)]+W+rim[1:-1]+m(plat)[::-1]+[(707,1051),(515,1051)]
def p(i,c,l,dd,x=''): return f'<path id="{i}" class="{c}" data-layer="{l}"{x} d="{dd}"/>'
w='rm-s-wall_built'
U=' data-unreached="1"'
g={'arena':('Arena',[
  p('floor-1','rm-f-floor_built','floor-L0',d(floor,' Z')+' '+d(mid,' Z'),' fill-rule="evenodd"'),
  p('wall-t963e3',w,'walls',d(rim)),
  p('wall-tf90a6',w,'walls',d(mid,' Z')),
  p('wall-1',w,'walls',d(W)), p('wall-2',w,'walls',d(m(W))),
  p('ledge-t7f574',w,'walls',d(ter)), p('ledge-1',w,'walls',d(m(ter))),
  p('ledge-2',w,'walls',d([(707,998),(746,998)])), p('ledge-3',w,'walls',d([(707,1051),(746,1051)]))]),
 'entrance-tunnel':('Entrance Tunnel',[
  p('floor-2','rm-f-floor_built','floor-L0',d([(380,998),(515,998),(515,1051),(380,1051)],' Z')),
  p('wall-tc49d5',w,'walls',d([(515,998),(707,998)])),
  p('wall-tf847f',w,'walls',d([(515,1051),(707,1051)])),
  p('wall-3',w,'walls',d([(515,998),(515,1051)])),
  p('wall-4',w,'walls',d([(515,998),(380,998),(380,1051),(515,1051)]),U)])}
s=open('out/drawing.svg').read()
s=re.sub(r'<g id=.*</g>\n','',s,flags=re.S)
body=''.join(f'<g id="{k}" data-name="{n}">\n'+'\n'.join(e)+'\n</g>\n' for k,(n,e) in g.items())
open('out/drawing.svg','w').write(s.replace('</svg>',body+'</svg>'))
