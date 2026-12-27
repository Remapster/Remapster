import re,subprocess
s=open('drawing.svg').read()
def p(i):
    d=re.search(r'id="%s"[^>]*? d="([^"]*)"'%i,s).group(1)
    return re.findall(r'(-?\d+),(-?\d+)',d)
w=p('wall-3')+p('wall-t18253')
e=p('wall-tc844c')+p('wall-4')+p('wall-5')
d='M'+' L'.join(','.join(q) for q in w+e[::-1])+' Z'
def add(area,x): print(subprocess.run(['./mgpy','svgq.py','add',area,x],capture_output=True,text=True))
add('canal','<path id="water.canal" data-layer="water" class="rm-f-water" d="%s"/>'%d)
add('mine-tunnels','<path id="water.pool" data-layer="water" class="rm-f-pond" d="M1005,1428 L999,1428 L990,1431 L985,1438 L986,1445 L994,1452 L1005,1452 L1008,1443 L1010,1436 Z"/>')
add('mine-tunnels','<path id="water.pool-edge" data-layer="water" class="rm-s-water_edge" d="M1005,1428 L1010,1436 L1008,1443 L1005,1452"/>')
