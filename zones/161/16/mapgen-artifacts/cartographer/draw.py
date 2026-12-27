p='out/drawing.svg'
s=open(p).read()
W='<path id="%s" class="rm-s-wall" data-layer="walls" d="%s"/>'
L=[('wall-1','M918,918 L980,918 L992,918 L1066,918 L1066,980 L1066,992 L1066,1066 L1004,1066 L992,1066 L918,1066 L918,1004 L918,992 Z'),
('ledge-1','M980,918 L980,980 L928,980'),
('ledge-2','M1004,928 L1004,980 L1066,980'),
('ledge-3','M918,1004 L980,1004 L980,1056'),
('ledge-4','M1056,1004 L1004,1004 L1004,1066'),
('ledge-5','M992,918 L992,941'),
('ledge-6','M1066,992 L1044,992'),
('ledge-7','M992,1066 L992,1044'),
('ledge-8','M918,992 L941,992'),
('wall-2','M980,980 L992,992 L1004,1004'),
('wall-3','M1004,980 L992,992 L980,1004')]
g='<g id="hall" data-name="Hall">\n<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" d="M918,918 L1066,918 L1066,1066 L918,1066 Z"/>\n'+'\n'.join(W%l for l in L)+'\n</g>\n'
assert 'id="hall"' not in s
open(p,'w').write(s.replace('</svg>',g+'</svg>'))
