import re
p='out/drawing.svg'; s=open(p).read()
s=s[:s.index('</defs>')+7]+'\n'
def F(i,d,l='floor-L0',x=''): return f'<path id="{i}" class="rm-f-floor_built" data-layer="{l}"{x} d="{d}"/>'
def W(i,d,l='walls',x=''): return f'<path id="{i}" class="rm-s-wall_built" data-layer="{l}"{x} d="{d}"/>'
def mir(d): return re.sub(r'(\d+),(\d+)',lambda m:f'{2048-int(m[1])},{m[2]}',d)
wcF="M990,980 L948,980 L948,1022 L956,1022 L956,1027 L964,1027 L964,1022 L972,1022 L972,1004 L990,1004 L990,996 L995,996 L995,988 L990,988 Z"
wcO="M995,988 L990,988 L990,980 L948,980 L948,1022 L956,1022 L956,1027"
wcI="M995,996 L990,996 L990,1004 L972,1004 L972,1022 L964,1022 L964,1027"
whF="M931,1027 L989,1027 L989,1085 L931,1085 Z"
whW="M956,1027 L931,1027 L931,1085 L989,1085 L989,1027 L964,1027"
arc="A79 79 0 0 1 963,1213"
G=[('north-hall','North Hall',[F('floor-1',"M995,963 L1053,963 L1053,1021 L995,1021 Z"),
 W('wall-t33b0c',"M995,988 L995,963 L1053,963 L1053,988"),W('wall-t82c5b',"M1053,996 L1053,1021 L1028,1021"),W('wall-t858fe',"M1020,1021 L995,1021 L995,996")]),
('west-corridor','West Corridor',[F('floor-2',wcF),W('wall-t00ab6',wcO),W('wall-td1ebb',wcI)]),
('east-corridor','East Corridor',[F('floor-3',mir(wcF)),W('wall-t3d472',mir(wcO)),W('wall-t84277',mir(wcI))]),
('west-hall','West Hall',[F('floor-4',whF),W('wall-td7cf4',whW)]),
('east-hall','East Hall',[F('floor-5',mir(whF)),W('wall-t0ca2f',mir(whW))]),
('stair-corridor','Stair Corridor',[F('floor-6',"M1020,1021 L1028,1021 L1028,1026 L1036,1026 L1036,1086 L1028,1086 L1028,1091 L1020,1091 L1020,1086 L1012,1086 L1012,1026 L1020,1026 Z"),
 W('wall-t7ee83',"M1020,1021 L1020,1026 L1012,1026 L1012,1086 L1020,1086 L1020,1091"),W('wall-t3057d',"M1028,1021 L1028,1026 L1036,1026 L1036,1086 L1028,1086 L1028,1091")]),
('arena','Arena',[F('floor-7',"M1012,1091 L1036,1091 L1036,1123 L1085,1123 L1085,1180 L1077,1180 L1077,1205 L1085,1213 "+arc+" L971,1205 L971,1180 L963,1180 L963,1123 L1012,1123 Z M1024,1188 A14 14 0 1 0 1024,1216 A14 14 0 1 0 1024,1188 Z",x=' fill-rule="evenodd"'),
 F('floor-8',"M1020,1185 L1028,1185 L1028,1200 L1020,1200 Z",'floor-L1'),
 W('wall-t75939',"M1020,1091 L1012,1091 L1012,1123 L963,1123 L963,1180 L971,1180 L971,1205 L963,1213"),
 W('wall-tb4057',"M1028,1091 L1036,1091 L1036,1123 L1085,1123 L1085,1180 L1077,1180 L1077,1205 L1085,1213"),
 W('wall-1',"M1085,1213 "+arc),
 W('ledge-t6403a',"M971,1180 L1017,1180 L1017,1185 A19 19 0 1 0 1031,1185 L1031,1180 L1077,1180"),
 W('wall-t32c15',"M1020,1189 L1020,1200 L1028,1200 L1028,1189 A14 14 0 1 1 1020,1189 Z",x=' data-pit="1"'),
 W('wall-2',"M1020,1189 L1028,1189",'walls-hidden')])]
for i,n,e in G: s+=f'<g id="{i}" data-name="{n}">\n'+'\n'.join(e)+'\n</g>\n'
open(p,'w').write(s+'</svg>\n')
