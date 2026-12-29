import re
p='out/drawing.svg'; s=open(p).read()
head=s[:s.index('</defs>')+7]
W='rm-s-wall_built'
def wall(i,d,extra=''): return f'<path id="{i}" class="{W}" data-layer="walls" {extra}d="{d}"/>'
def floor(i,d,l='floor-L0'): return f'<path id="{i}" class="rm-f-floor_built" data-layer="{l}" d="{d}"/>'
def box(a,b,c,d): return f'M{a},{b} L{c},{b} L{c},{d} L{a},{d} Z'
G=[
('north-chamber','North chamber',[
 floor('floor-1',box(995,835,1053,895)),
 wall('wall-t7afc3','M995,859 L995,835 L1053,835 L1053,859'),
 wall('wall-t19557','M995,869 L995,895 L1019,895'),
 wall('wall-t4990c','M1053,869 L1053,895 L1029,895')]),
('west-corridor','West corridor',[
 floor('floor-2','M995,852 L948,852 L948,899 L972,899 L972,876 L995,876 Z'),
 wall('wall-t328f4','M995,852 L948,852 L948,899'),
 wall('wall-tc7b3e','M995,876 L972,876 L972,899')]),
('east-corridor','East corridor',[
 floor('floor-3','M1053,852 L1100,852 L1100,899 L1076,899 L1076,876 L1053,876 Z'),
 wall('wall-t6befd','M1053,852 L1100,852 L1100,899'),
 wall('wall-t7c8ef','M1053,876 L1076,876 L1076,899')]),
('west-chamber','West chamber',[
 floor('floor-4',box(931,899,989,957)),
 wall('wall-t8040e','M955,899 L931,899 L931,957'),
 wall('wall-t4bfb2','M965,899 L989,899 L989,957 L931,957')]),
('east-chamber','East chamber',[
 floor('floor-5',box(1059,899,1117,957)),
 wall('wall-t6785c','M1093,899 L1117,899 L1117,957'),
 wall('wall-t2eab3','M1083,899 L1059,899 L1059,957 L1117,957')]),
('middle-corridor','Middle corridor',[
 floor('floor-6',box(1012,895,1036,995)),
 wall('wall-t223c3','M1012,895 L1012,960 L1019,960'),
 wall('wall-tb409c','M1036,895 L1036,960 L1029,960')]),
('great-hall','Great hall',[
 floor('floor-7',box(963,995,1085,1052)),
 floor('floor-8','M971,1052 L971,1077 L962,1088 A89,89 0 0 0 1086,1088 L1077,1077 L1077,1052 L1032,1052 L1032,1056 A20,20 0 1 1 1016,1056 L1016,1052 Z'),
 floor('floor-9','M1016,1052 L1016,1056 A20,20 0 1 0 1032,1056 L1032,1052 Z M1020,1061 L1020,1072 L1028,1072 L1028,1061 A14,14 0 1 1 1020,1061 Z'),
 floor('floor-10',box(1020,1057,1028,1072),'floor-L1'),
 wall('wall-t556e2','M1012,960 L1012,995 L963,995 L963,1052 L971,1052'),
 wall('wall-tf4819','M1036,960 L1036,995 L1085,995 L1085,1052 L1077,1052'),
 wall('wall-tc656e','M971,1052 L971,1077 L962,1088'),
 wall('wall-t0442f','M1077,1052 L1077,1077 L1086,1088'),
 wall('wall-1','M962,1088 A89,89 0 0 0 1086,1088'),
 wall('ledge-tff724','M971,1052 L1016,1052'),
 wall('ledge-1','M1032,1052 L1077,1052'),
 wall('ledge-2','M1016,1052 L1016,1056 A20,20 0 1 0 1032,1056 L1032,1052'),
 wall('wall-2','M1020,1061 L1020,1072 L1028,1072 L1028,1061 A14,14 0 1 1 1020,1061 Z','data-pit="1" ')]),
]
out=head+'\n'+''.join(f'<g id="{i}" data-name="{n}">\n'+'\n'.join(x)+'\n</g>\n' for i,n,x in G)+'</svg>\n'
open(p,'w').write(out)
