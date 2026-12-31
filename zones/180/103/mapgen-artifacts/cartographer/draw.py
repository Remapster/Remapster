import re
m=lambda P:[(2054-x,y) for x,y in P]
rimNW=[(987,414),(918,454),(878,523),(878,603)]
pilN=[(987,414),(1005,421),(1010,446),(1019,463),(1027,466),(1035,463),(1044,446),(1049,421),(1067,414)]
pilW=[(878,603),(893,615),(918,607),(936,606),(943,612),(944,620),(934,636),(915,653),(918,672)]
rimSW=[(918,672),(987,712)]
def ribs(ys,start,end):
    P=[start]
    for a,b in ys: P+=[(987,a),(996,a),(996,b),(987,b)]
    return P+[end]
c1=ribs([(747,774),(923,950),(1099,1126)],(987,712),(987,1218))
c2=ribs([(1275,1302)],(987,1218),(987,1342))
c3=ribs([(1451,1478),(1592,1618)],(987,1342),(987,1649))+[(999,1649),(999,1656)]
# corridor sides as one line each: c1+c2, then c3
north=c1[:-1]+c2[1:]
d=lambda P,z='':'M'+' L'.join(f'{x},{y}' for x,y in P)+z
w=lambda i,P:f'<path id="{i}" class="rm-s-wall_built" data-layer="walls" d="{d(P)}"/>'
f=lambda i,l,P,x='':f'<path id="{i}" class="rm-f-floor_built" data-layer="{l}"{x} d="{d(P,"Z")}"/>'
arenaW=pilN[::-1]+rimNW[1:]+pilW[1:]+rimSW[1:]   # from (1067,414) west round to (987,712)
arena=arenaW+m(rimSW)[::-1]+m(pilW)[::-1][1:]+m(rimNW)[::-1][1:-1]
arena_ccw=arenaW[::-1][:-1]+m(rimNW)+m(pilW)[1:]+m(rimSW)[1:]
side=north[:-1]+c3
corr=side+m(side)[::-1]
i=side.index((987,1302)); S=side[i:]
outline=side[1:i+1][::-1]+arena_ccw+m(side[1:i+1])
s=open('out/drawing.svg').read()
s=re.sub(r'(</defs>).*(</svg>)',r'\1\n@@\n\2',s,flags=re.S)
g=['<g id="arena" data-name="Arena">',f('floor-1','floor-L0',arena),
 w('wall-tea319',outline),'</g>',
 '<g id="corridor" data-name="Corridor">',f('floor-2','floor-L0',corr),
 f('floor-3','context',[(999,1656),(1055,1656),(1055,1704),(999,1704)],' data-covered="yes"'),
 w('wall-te3f81.1',S),w('wall-te3f81.2',m(S)),'</g>']
open('out/drawing.svg','w').write(s.replace('@@','\n'.join(g)))
