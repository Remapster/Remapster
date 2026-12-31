import re
P='out/drawing.svg'
s=open(P).read()
s=re.sub(r'</defs>.*</svg>','</defs>\n@@\n</svg>',s,flags=re.S)
F='class="rm-f-floor_built" data-layer="floor-L0"'
W='class="rm-s-wall_built" data-layer="walls"'
pit=[(982,690),(951,690),(910,649),(910,618),(930,602),(930,550),(910,534),(910,503),(951,462),(982,462),(998,482),(1050,482),(1066,462),(1097,462),(1138,503),(1138,534),(1118,550),(1118,602),(1138,618),(1138,649),(1097,690),(1066,690),(1046,670)]
L=lambda p:'M'+' L'.join(f'{x},{y}' for x,y in p)
arc='A38,38 0 1 1 1046,607'
# clockwise round the shaft from the bridge's west foot; bridge and platform stay floor
pitw='M1002,607 '+arc+' L1046,670 L1066,690 L1097,690 L1138,649 L1138,618 L1118,602 L1118,550 L1138,534 L1138,503 L1097,462 L1066,462 L1050,482 L998,482 L982,462 L951,462 L910,503 L910,534 L930,550 L930,602 L910,618 L910,649 L951,690 L982,690 L1002,670 Z'
W_=[(1007,763),(899,763),(837,701),(837,602),(823,602),(823,550),(837,550),(837,451),(899,389),(998,389),(998,375)]
ring=W_+[(2048-x,y) for x,y in reversed(W_)]
cw=[(1007,788),(982,788),(982,880),(1003,880),(1003,896),(982,896),(982,1088),(1003,1088),(1003,1104),(982,1104),(982,1203)]
ce=[(2048-x,y) for x,y in cw]
hw=[(1007,1203),(899,1203),(899,1242),(878,1262),(878,1382),(824,1382),(824,1434),(878,1434)]
he=[(2048-x,y) for x,y in hw]
end=[(878,1434),(878,1616),(1170,1616),(1170,1434)]
bw=[(878,1434),(898,1466),(914,1494),(942,1526),(978,1554),(1008,1567)]
bar=bw+[(2048-x,y) for x,y in reversed(bw)]
def p(id,a,d,x=''): return f'<path id="{id}" {a}{x} d="{d}"/>'
g=lambda i,n,b:f'<g id="{i}" data-name="{n}">\n'+'\n'.join(b)+'\n</g>'
out='\n'.join([
g('ring','Ring',[p('floor-1',F,L(ring)+' Z '+pitw),
 p('wall-t38055',W,L(ring)),
 p('wall-t0796c',W,pitw,' data-pit="1"')]),
g('corridor','Corridor',[p('floor-2',F,L([(1007,763)]+cw+ce[::-1]+[(1041,763)])+' Z'),
 p('wall-t2aeee',W,L([(1007,763)]+cw)),
 p('wall-t32846',W,L([(1041,763)]+ce))]),
g('south-hall','South hall',[p('floor-3',F,L(hw+end[1:3]+he[::-1])+' Z'),
 p('wall-t8f82e',W,L(hw)),p('wall-t813cb',W,L(he)),
 p('wall-1','class="rm-s-wall" data-layer="walls"',L(bar)),
 p('wall-2',W,L(end),' data-unreached="1"')])])
open(P,'w').write(s.replace('@@',out))
