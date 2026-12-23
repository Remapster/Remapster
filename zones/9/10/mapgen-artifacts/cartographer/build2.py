P=lambda pts:' '.join(('M' if i==0 else 'L')+f'{x},{y}' for i,(x,y) in enumerate(pts))
S,E=928,1136   # the warps: zi9e south, z09e and z09g east
a=[(979,S),(979,890),(966,890),(966,838),(1017,838),(1017,851),(1030,851),(1030,838),(1082,838),(1082,851),(E,851)]
b=[(E,877),(1082,877),(1082,915),(E,915)]
c=[(E,941),(1082,941),(1082,954),(1030,954),(1030,877),(1017,877),(1017,890),(1005,890),(1005,S)]
w=lambda i,p:f'<path id="{i}" data-layer="walls" class="rm-s-wall_built" d="{P(p)}"/>\n'
s=open('out/drawing.svg').read()
s=s[:s.index('</defs>')+7]+'\n<g id="north-wing" data-name="North Rooms">\n'
s+=f'<path id="floor-2" data-layer="floor-L0" class="rm-f-floor_built" d="{P(a+b+c)} Z"/>\n'
s+=w('wall-tdf0bf',a)+w('wall-t60b46',b)+w('wall-t72184',c)+'</g>\n</svg>\n'
open('out/drawing.svg','w').write(s)
