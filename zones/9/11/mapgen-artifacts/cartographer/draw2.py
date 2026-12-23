p='out/drawing.svg'
s=open(p).read()
head=s[:s.index('</defs>')+7]
def f(i,d): return f'<path id="{i}" class="rm-f-floor_built" data-layer="floor-L0" d="{d}"/>'
def w(i,d): return f'<path id="wall-t{i}" class="rm-s-wall_built" data-layer="walls" d="{d}"/>'
A=[
('north-rooms','North Rooms',[
 f('floor-2','M966,838 L1017,838 L1017,851 L1030,851 L1030,838 L1082,838 L1082,954 L1030,954 L1030,877 L1017,877 L1017,890 L966,890 Z'),
 w('976ac','M987,890 L966,890 L966,838 L1017,838 L1017,851 L1030,851'),
 w('2a142','M1030,851 L1030,838 L1082,838 L1082,859'),
 w('02f43','M997,890 L1017,890 L1017,877 L1030,877'),
 w('b0169','M1030,877 L1030,954 L1082,954 L1082,933'),
 w('0d524','M1082,869 L1082,923')]),
('south-corridor','South Corridor',[
 f('floor-1','M979,890 L1005,890 L1005,928 L979,928 Z'),
 w('592e2','M979,890 L979,928'),
 w('8217f','M1005,890 L1005,928')]),
('east-corridors','East Corridors',[
 f('floor-3','M1082,851 L1136,851 L1136,877 L1082,877 Z'),
 f('floor-4','M1082,915 L1136,915 L1136,941 L1082,941 Z'),
 w('b6b83','M1082,851 L1136,851'),
 w('3940b','M1082,877 L1136,877'),
 w('f79d1','M1082,915 L1136,915'),
 w('9d8cd','M1082,941 L1136,941')]),
]
open(p,'w').write(head+'\n'+'\n'.join(f'<g id="{i}" data-name="{n}">\n'+'\n'.join(e)+'\n</g>' for i,n,e in A)+'\n</svg>\n')
