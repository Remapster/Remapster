import re
p='out/drawing.svg'; s=open(p).read()
s=s[:s.index('</defs>')+7]
W=lambda i,d:f'<path id="{i}" class="rm-s-wall_built" data-layer="walls" d="{d}"/>'
F=lambda i,d:f'<path id="{i}" class="rm-f-floor_built" data-layer="floor-L0" d="{d}"/>'
def stand(i,x0,x1,y0,y1): return W(i,f'M{x0},{y0} L{x0},{y1} L{x1},{y1} L{x1},{y0}')
g=[('arena','Arena',[
 F('floor-1','M947,947 L1101,947 L1101,1101 L947,1101 Z'),
 W('wall-ta79d1','M856,1013 L947,1013 L947,947 L1101,947 L1101,1013 L1192,1013'),
 W('wall-tcde11','M856,1035 L947,1035 L947,1101 L1101,1101 L1101,1035 L1192,1035'),
 stand('wall-tdc2fd',965,993,947,955), stand('wall-tff226',1010,1038,947,955), stand('wall-tdb25d',1055,1083,947,955),
 stand('wall-t4b433',965,993,1101,1093), stand('wall-t50e9b',1010,1038,1101,1093), stand('wall-ta114a',1055,1083,1101,1093)]),
('west-corridor','West corridor',[
 F('floor-2','M856,1013 L947,1013 L947,1035 L856,1035 Z'),
 W('wall-t813b1','M856,1013 L856,1035'),
 W('wall-1','M934,1013 L934,1017'), W('wall-2','M934,1035 L934,1031')]),
('east-corridor','East corridor',[
 F('floor-3','M1101,1013 L1192,1013 L1192,1035 L1101,1035 Z'),
 W('wall-t7e3e3','M1192,1013 L1192,1035'),
 W('wall-3','M1114,1013 L1114,1017'), W('wall-4','M1114,1035 L1114,1031')]),
('rim','Rim',[
 W('wall-t4143d','M928,1013 L928,928 L1120,928 L1120,1013'),
 W('wall-t2f29d','M928,1035 L928,1120 L1120,1120 L1120,1035')])]
for i,n,c in g: s+=f'\n<g id="{i}" data-name="{n}">\n'+'\n'.join(c)+'\n</g>'
open(p,'w').write(s+'\n</svg>\n')
