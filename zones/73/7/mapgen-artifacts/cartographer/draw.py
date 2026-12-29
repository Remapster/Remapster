import re
F='rm-f-floor_built';W='rm-s-wall_built'
ARC='A92,92 0 0 1'
def wall(i,d,x=''): return f'<path id="{i}" class="{W}" data-layer="walls"{x} d="{d}"/>'
def fl(i,d,l='floor-L0'): return f'<path id="{i}" class="{F}" fill-rule="evenodd" data-layer="{l}" d="{d}"/>'
pit='M1020,859 A14,14 0 1 1 1028,859 L1028,848 L1020,848 Z'
hall='M963,868 L971,868 L971,843 L960,832 '+ARC+' 1088,832 L1077,843 L1077,868 L1085,868 L1085,925 L1036,925 L1036,960 L1012,960 L1012,925 L963,925 Z'
def sq(x,y): return f'M{x},{y} H{x+58} V{y+58} H{x} Z'
G=[('north-hall','North Hall',[
 fl('floor-1',hall+' M1010,845 A14,14 0 1 1 1038,845 A14,14 0 1 1 1010,845 Z'),
 fl('floor-2','M1020,848 H1028 V863 H1020 Z','floor-L1'),
 wall('wall-t9769b','M971,868 L971,843 L960,832'),
 wall('wall-1','M960,832 '+ARC+' 1088,832'),
 wall('wall-t1d337','M1077,868 L1077,843 L1088,832'),
 wall('wall-tb5dab','M971,868 L963,868 L963,925 L1012,925 L1012,960 L1019,960'),
 wall('wall-t924d2','M1077,868 L1085,868 L1085,925 L1036,925 L1036,960 L1029,960'),
 wall('ledge-tfebcc','M971,868 L1016,868'),
 wall('ledge-tb5107','M1077,868 L1032,868'),
 wall('ledge-tb6aa0','M1016,868 L1016,864 A20,20 0 1 1 1032,864 L1032,868'),
 wall('wall-2',pit,' data-pit="1"')]),
('stair-hall','Stair Hall',[
 fl('floor-3','M1012,960 H1036 V1027 H1012 Z'),
 wall('wall-tc2f4b','M1012,960 L1012,1027'),wall('wall-tf05a4','M1036,960 L1036,1027')]),
('west-room','West Room',[fl('floor-4',sq(931,963)),
 wall('wall-tc4bd6','M964,1021 L989,1021 L989,963 L931,963 L931,1021 L956,1021')]),
('east-room','East Room',[fl('floor-5',sq(1059,963)),
 wall('wall-tc2e3d','M1084,1021 L1059,1021 L1059,963 L1117,963 L1117,1021 L1092,1021')]),
('south-room','South Room',[fl('floor-6',sq(995,1027)),
 wall('wall-tbaeaf','M1020,1027 L995,1027 L995,1052'),
 wall('wall-t2e32f','M1028,1027 L1053,1027 L1053,1052'),
 wall('wall-t3a69a','M995,1060 L995,1085 L1053,1085 L1053,1060')]),
('west-passage','West Corridor',[fl('floor-7','M948,1021 H972 V1044 H995 V1068 H948 Z'),
 wall('wall-t078f5','M972,1021 L972,1044 L995,1044'),
 wall('wall-t844bf','M995,1068 L948,1068 L948,1021')]),
('east-passage','East Corridor',[fl('floor-8','M1100,1021 H1076 V1044 H1053 V1068 H1100 Z'),
 wall('wall-t95bcc','M1076,1021 L1076,1044 L1053,1044'),
 wall('wall-t03db5','M1053,1068 L1100,1068 L1100,1021')])]
s=open('drawing.svg').read()
b=''.join(f'<g id="{i}" data-name="{n}">\n'+'\n'.join(e)+'\n</g>\n' for i,n,e in G)
open('out/drawing.svg','w').write(s.replace('</svg>',b+'</svg>'))
