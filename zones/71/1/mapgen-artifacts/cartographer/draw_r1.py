import json
p='out/drawing.svg'; s=open(p).read()
s=s[:s.index('</defs>')+7]
W=lambda i,d,l='walls':f'<path id="{i}" class="rm-s-wall_built" data-layer="{l}" d="{d}"/>'
H=lambda i,d:W(i,d,'walls-hidden')
F=lambda i,d,l='floor-L0':f'<path id="{i}" class="rm-f-floor_built" data-layer="{l}" d="{d}"/>'
g=[('arena','Arena',[F('floor-1','M947,947 L1101,947 L1101,1101 L947,1101 Z')]),
('west-corridor','West corridor',[
 F('floor-2','M856,1013 L947,1013 L947,1035 L856,1035 Z'),
 F('floor-4','M816,1013 L856,1013 L856,1035 L816,1035 Z','context'),
 W('wall-t813b1.1','M856,1013 L928,1013'),W('wall-t813b1.2','M856,1035 L928,1035'),
 H('wall-t813b1.3','M928,1013 L947,1013'),H('wall-t813b1.4','M928,1035 L947,1035'),
 ]),
('east-corridor','East corridor',[
 F('floor-3','M1101,1013 L1192,1013 L1192,1035 L1101,1035 Z'),
 W('wall-t7e3e3.1','M1120,1013 L1192,1013 L1192,1035 L1120,1035'),
 H('wall-t7e3e3.2','M1101,1013 L1120,1013'),H('wall-t7e3e3.3','M1101,1035 L1120,1035'),
 ]),
('rim','Gallery',[
 F('floor-5','M928,928 L1120,928 L1120,1120 L928,1120 Z M947,947 L947,1101 L1101,1101 L1101,947 Z','floor-L1'),
 W('wall-ta79d1','M947,947 L1101,947 L1101,1101 L947,1101 Z'),
 W('wall-t4143d','M928,928 L1120,928 L1120,1120 L928,1120 Z')])]
for i,n,c in g: s+=f'\n<g id="{i}" data-name="{n}">\n'+'\n'.join(c)+'\n</g>'
open(p,'w').write(s+'\n</svg>\n')
