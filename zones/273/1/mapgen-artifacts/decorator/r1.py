import re,json
p='out/decor.svg'; s=open(p).read()
hole="M1008,590 L1008,592 L1010,594 L1013,595 L1016,594 L1018,592 L1018,590 L1016,587 L1013,586 L1010,587 Z"
pit=re.search(r'id="wall-92"[^>]* d="([^"]+)"',open('drawing.svg').read())[1]
s=re.sub(r'<path id="water.shaft-pool"[^>]*/>',f'<path id="water.shaft-pool" class="rm-f-pond" data-layer="water" d="{hole}"/>',s)
s=re.sub(r'<path id="water.shaft-pool.edge"[^>]*/>',f'<path id="water.shaft-pool.edge" class="rm-s-water_edge" data-layer="water" d="{hole}"/>',s)
s=re.sub(r'(<g id="south-caves"[^>]*>\n)',lambda m:m[1]+f'<path id="water.shaft" class="rm-f-pond" data-layer="water" d="{pit}"/>\n',s)
def put(i,x,y,tr):
    global s
    s,n=re.subn(rf'<use id="{i}"[^>]*/>',f'<use id="{i}" href="#rm-one-way" data-layer="decorations" x="{x-39.6:g}" y="{y-18.9:g}" width="100.8" height="36" transform="{tr}"/>',s); assert n==1
put('one-way-w1',635,926,'translate(1270 0) scale(-1 1) rotate(9 635 926)')
for i,x,y,a in (('w3',559,993,-3),('w4',711,994,179),('w5',636,1056,185)): put('one-way-'+i,x,y,f'rotate({a} {x} {y})')
open(p,'w').write(s)
