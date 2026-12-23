P=lambda pts:' '.join(('M' if i==0 else 'L')+f'{x},{y}' for i,(x,y) in enumerate(pts))
S,E=901,1109   # floor and walls end here; context runs to the warps at y 928 and x 1136
floor=[(979,S),(979,890),(966,890),(966,838),(1017,838),(1017,851),(1030,851),(1030,838),(1082,838),(1082,851),(E,851),(E,877),(1082,877),(1082,915),(E,915),(E,941),(1082,941),(1082,954),(1030,954),(1030,877),(1017,877),(1017,890),(1005,890),(1005,S)]
walls={
 'wall-tdf0bf':[(987,890),(966,890),(966,838),(1017,838),(1017,851),(1030,851),(1030,838),(1082,838),(1082,859)],
 'wall-tcdb25':[(1082,869),(1082,923)],
 'wall-t72184':[(1082,933),(1082,954),(1030,954),(1030,877),(1017,877),(1017,890),(997,890)],
 'wall-t6bbbf':[(979,890),(979,S)],'wall-t9ac5f':[(1005,890),(1005,S)],
 'wall-t9e014':[(1082,851),(E,851)],'wall-t60b46':[(1082,877),(E,877)],
 'wall-t306ff':[(1082,915),(E,915)],'wall-t1439c':[(1082,941),(E,941)]}
ctx={'floor-3':(979,S,1005,928),'floor-4':(E,851,1136,877),'floor-5':(E,915,1136,941)}
F='rm-f-floor_built'
o=f'<path id="floor-2" data-layer="floor-L0" class="{F}" d="{P(floor)} Z"/>\n'
for i,(a,b,c,d) in ctx.items(): o+=f'<path id="{i}" data-layer="context" class="{F}" d="{P([(a,b),(c,b),(c,d),(a,d)])} Z"/>\n'
for i,p in walls.items(): o+=f'<path id="{i}" data-layer="walls" class="rm-s-wall_built" d="{P(p)}"/>\n'
s=open('out/drawing.svg').read()
open('out/drawing.svg','w').write(s[:s.index('</defs>')+7]+'\n<g id="north-wing" data-name="North Rooms">\n'+o+'</g>\n</svg>\n')
