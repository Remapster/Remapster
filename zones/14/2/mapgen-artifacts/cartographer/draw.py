import re
S='./'
w=open(S+'walls.svg').read()
def pts(i):
    d=re.search(r'id="%s"[^>]* d="([^"]+)"'%i,w).group(1)
    return [tuple(map(int,p.split(','))) for p in re.findall(r'-?\d+,-?\d+',d)]
def D(p,z=False): return 'M'+' L'.join('%d,%d'%q for q in p)+(' Z' if z else '')
mir=lambda p:[(x,2048-y) for x,y in p]
a=pts('wall-tac1aa')
i=a.index((996,1063)); hall=a[i:]            # south sill, round by the west, to 996,985
assert hall[-1]==(996,985)
stairN=[(859,1002),(948,1002),(954,999),(962,992),(971,987),(981,985),(996,985),(1008,986),(1016,993),(1037,995),(1037,1006),(1046,1006),(1046,1002)]
corrN=[(1046,1002),(1528,1002)]
land=stairN[6:]
E=1496
floor=hall+land[1:]+[(E,1002),(E,1046)]+mir(land)[::-1][:-1]
cols=['wall-t3b911','wall-t6afe6','wall-tfb505','wall-t05f34']
mach=['wall-t6c7a0','wall-td4a2f']
fl=D(floor,1)+' '+' '.join(D(pts(c),1) for c in cols+mach)
plat=[(696,1011),(668,1011),(657,1002),(647,992),(620,992),(605,1014),(605,1034),(620,1056),(647,1056),(657,1046),(668,1037),(696,1037)]
W=lambda i,d:'<path id="%s" class="rm-s-wall" data-layer="walls" d="%s"/>'%(i,d)
F=lambda i,l,d:'<path id="%s" class="rm-f-floor_field" data-layer="%s" fill-rule="evenodd" d="%s"/>'%(i,l,d)
out=['<g id="hall" data-name="Hall">',F('floor-1','floor-L0',fl),W('wall-tac1aa',D(hall)),
 W('ledge-te7d25',D(plat))]+[W(c,D(pts(c),1)) for c in cols+mach]+['</g>',
 '<g id="landing" data-name="Stairs and landing">',W('ledge-t26d59',D(stairN)),W('ledge-t5b510',D(mir(stairN))),'</g>',
 '<g id="corridor" data-name="Corridor to Promyvion - Dem">',
 F('floor-2','context',D([(E,1002),(1528,1002),(1528,1046),(E,1046)],1)),
 W('wall-t7b712',D([(1046,1002),(E,1002)])),W('wall-tb97bb',D([(1046,1046),(E,1046)])),'</g>']
p=S+'out/drawing.svg'; s=open(p).read()
s=s[:s.index('</defs>')+7]+'\n'+'\n'.join(out)+'\n</svg>\n'
open(p,'w').write(s)
