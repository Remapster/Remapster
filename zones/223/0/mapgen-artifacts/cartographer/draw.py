import re
P=[(955,376),(907,426),(877,482),(855,540),(843,589),(829,638),(802,691),(771,738),(739,843),(722,942)]
S=[(722,942),(714,1048),(722,1154)]
A=[(722,1154),(738,1253),(766,1357),(789,1406),(801,1458),(809,1560),(838,1668),(916,1746)]
m=lambda q:[(2048-x,y) for x,y in q]
apex=(1024,340); st=(1024,1775)
d=lambda q,z='':'M'+' L'.join('%d,%d'%p for p in q)+z
left=[apex]+P+S[1:]+A[1:]+[st]
outline=left+m(left[1:-1])[::-1]
fm=[(1078,547),(1078,691),(1062,725),(1024,742),(986,725),(970,691),(970,547),(986,514),(1024,496),(1062,514)]
well=[(965,869),(965,953),(987,1024),(1061,1024),(1083,953),(1083,869)]
cab=[(964,1176),(964,1433),(899,1489),(878,1560),(899,1631),(953,1685),(1024,1703)]
cab=cab+m(cab[:-1])[::-1]
eng=[(1024,1454),(972,1468),(932,1508),(918,1560),(932,1612),(972,1652)]
eng=eng+[(1024,1666)]+m(eng[1:])[::-1]
h=[(1024,197),(991,215),(960,239),(863,359),(826,441),(809,509),(791,616),(736,721),(698,832),(680,936),(674,1048),(680,1154),(696,1259),(727,1366),(770,1464),(780,1570),(810,1684),(900,1774),(1024,1807)]
hull=h+m(h[1:-1])[::-1]
W=lambda i,q,z='',x='':f'<path id="{i}" class="rm-s-wall_built" data-layer="walls"{x} d="{d(q,z)}"/>'
b=f'''<g id="hull" data-name="Hull">
{W("wall-tcea24",hull," Z",' data-unreached="1"')}
</g>
<g id="main-deck" data-name="Main Deck">
<path id="floor-1" class="rm-f-floor_built" data-layer="floor-L0" fill-rule="evenodd" d="{d(outline,' Z')} {d(fm,' Z')} {d(well,' Z')}"/>
{W("wall-t6e90c",S)}
{W("wall-t1e1fd",m(S))}
{W("wall-tb59fd",A+[st]+m(A)[::-1])}
</g>
<g id="foredeck" data-name="Foredeck">
{W("wall-td85e3",[apex]+P)}
{W("wall-t5e805",[apex]+m(P))}
{W("wall-t11c28",fm," Z")}
</g>
<g id="stairs-down" data-name="Stairs to the Lower Deck">
<path id="floor-2" class="rm-f-floor_built" data-layer="context" data-covered="no" d="{d(well," Z")}"/>
{W("wall-t85be2",well)}
</g>
<g id="cabin" data-name="Raised cabin">
{W("wall-tccbee",cab)}
{W("wall-t61d59",eng," Z")}
</g>
'''
s=open('drawing.svg').read()
open('out/drawing.svg','w').write(s.replace('</svg>',b+'</svg>'))
