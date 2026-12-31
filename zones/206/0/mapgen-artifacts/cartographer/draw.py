import re
m=lambda pts:[(x,2056-y) for x,y in reversed(pts)]
d=lambda p:"M"+" L".join(f"{x},{y}" for x,y in p)
west_n=[(410,612),(410,638),(387,674),(403,716),(407,758),(403,799),(387,841),(411,872),(411,904),(387,945),(403,986),(407,1028)]
west=west_n+m(west_n)[1:]
ne=[(582,612),(582,638),(605,674),(597,695),(599,716),(617,758),(647,778)]
front=[(647,778),(608,788),(584,804),(584,836),(608,852),(620,856),(628,872),(620,892),(620,930),(648,948),(680,958),(725,958),(725,992)]
north=[(410,612),(582,612)]
floor=west[::-1]+north[1:]+ne[1:]+front[1:]+m(front)+m(ne)[1:]
F='class="rm-f-floor_field"'; W='class="rm-s-wall" data-layer="walls"'
g=f'''<g id="entrance-hall" data-name="Entrance Hall">
<path id="floor-1" {F} data-layer="floor-L0" d="{d(floor)} Z"/>
<path id="floor-2" {F} data-layer="context" d="M725,992 L829,992 L829,1064 L725,1064 Z"/>
<path id="wall-t5f44d" {W} d="{d(west)}"/>
<path id="wall-t77fed" {W} d="{d(ne)}"/>
<path id="wall-te3523" {W} d="{d(front)}"/>
<path id="wall-t09b21" {W} d="{d(m(front))}"/>
<path id="wall-tdbc13" {W} d="{d(m(ne))}"/>
<path id="wall-1" {W} d="M410,612 L582,612"/>
<path id="wall-2" {W} d="M410,1444 L582,1444"/>
</g>
'''
s=open('out/drawing.svg').read()
s=re.sub(r'<g id="entrance-hall".*?</g>\n','',s,flags=re.S)
open('out/drawing.svg','w').write(s.replace('</svg>',g+'</svg>'))
