W='rm-s-wall_built'
def w(i,d,layer='walls',x=''): return f'<path id="{i}" class="{W}" data-layer="{layer}"{x} d="{d}"/>'
def f(d,l='floor-L0'): return f'<path id="auto" class="rm-f-floor_built" data-layer="{l}" d="{d}"/>'
G=[('north-hall','North Hall',[
 f('M962,961 A85,85 0 0 1 1086,961 L1077,971 L1077,996 L1085,996 L1085,1053 L963,1053 L963,996 L971,996 L971,971 Z M1028,985 A13,13 0 1 0 1020,985 L1020,977 L1028,977 Z'),
 f('M1020,977 L1028,977 L1028,991 L1020,991 Z','floor-L1'),
 w('auto','M962,961 A85,85 0 0 1 1086,961'),
 w('wall-t78cb2','M971,996 L971,971 L962,961'),
 w('wall-t3bd5f','M1077,996 L1077,971 L1086,961'),
 w('wall-tad018','M1012,1088 L1012,1053 L963,1053 L963,996 L971,996'),
 w('wall-tfb9aa','M1036,1088 L1036,1053 L1085,1053 L1085,996 L1077,996'),
 w('ledge-tff63a','M971,996 L1016,996 L1016,991'),
 w('ledge-t64aac','M1077,996 L1032,996 L1032,991'),
 w('ledge-tda9db','M1016,991 A20,20 0 1 1 1032,991'),
 w('auto','M1028,985 A13,13 0 1 0 1020,985 L1020,977 L1028,977 Z',x=' data-hole="1"'),
 w('auto','M1020,985 A13,13 0 0 0 1028,985','walls-hidden')]),
('corridor','Corridor',[
 f('M1012,1053 L1036,1053 L1036,1152 L1012,1152 Z'),
 w('wall-t7f0fc','M1012,1088 L1020,1088'),
 w('wall-t4232f','M1036,1088 L1028,1088'),
 w('wall-t0884e','M1012,1088 L1012,1152'),
 w('wall-te7276','M1036,1088 L1036,1152')]),
('south-chamber','South Chamber',[
 f('M994,1152 L1054,1152 L1054,1213 L994,1213 Z'),
 w('wall-t2ffd6','M1020,1152 L994,1152 L994,1180'),
 w('wall-t8af46','M1028,1152 L1054,1152 L1054,1180'),
 w('wall-t0b56b','M1054,1188 L1054,1213 L994,1213 L994,1188')]),
('west-chamber','West Chamber',[
 f('M931,1091 L989,1091 L989,1150 L931,1150 Z'),
 w('wall-tdacce','M964,1150 L989,1150 L989,1091 L931,1091 L931,1150 L956,1150')]),
('east-chamber','East Chamber',[
 f('M1059,1091 L1117,1091 L1117,1150 L1059,1150 Z'),
 w('wall-tfbb76','M1092,1150 L1117,1150 L1117,1091 L1059,1091 L1059,1150 L1084,1150')]),
('west-passage','West Passage',[
 f('M948,1150 L972,1150 L972,1172 L994,1172 L994,1196 L948,1196 Z'),
 w('wall-tcb53d','M948,1150 L948,1196 L994,1196'),
 w('wall-td0d41','M972,1150 L972,1172 L994,1172')]),
('east-passage','East Passage',[
 f('M1076,1150 L1100,1150 L1100,1196 L1054,1196 L1054,1172 L1076,1172 Z'),
 w('wall-t03f27','M1100,1150 L1100,1196 L1054,1196'),
 w('wall-t56c7f','M1076,1150 L1076,1172 L1054,1172')])]
import re
n=[0]
def num(m):
  n[0]+=1; return 'id="%s-%d" class="rm-%s'%('floor' if m[1]=='f' else 'wall',n[0],m[1])
G=[(a,b,[re.sub(r'id="auto" class="rm-(.)',num,x) for x in c]) for a,b,c in G]
p='out/drawing.svg';s=open(p).read();s=s[:s.index('</defs>')+7]+'\n'
for i,n,c in G: s+=f'<g id="{i}" data-name="{n}">\n'+'\n'.join(c)+'\n</g>\n'
open(p,'w').write(s+'</svg>\n')
