import re
s=open('out/drawing.svg').read()
west='M1079,1104 L1070,1086 L1058,1085 L1051,1089 L1066,1105 L1050,1122 L1042,1140 L1041,1158 L1050,1174 L1057,1188 L1060,1203 L1053,1212 L1066,1218 L1072,1217 L1079,1200 Z'
east='M1097,1104 L1106,1086 L1124,1086 L1135,1100 L1145,1115 L1157,1130 L1161,1143 L1161,1155 L1136,1155 L1131,1168 L1123,1182 L1121,1196 L1125,1209 L1108,1218 L1104,1217 L1097,1200 Z'
new=''.join(f'<path id="wall-{i}" class="rm-s-wall" data-layer="walls" data-pit="1" d="{d}"/>\n' for i,d in((41,west),(42,east)))
a=s.index('</g>',s.index('id="ring-hall"'))
s=s[:a]+new+s[a:]
s=re.sub(r'<path id="wall-(t53b4e|40)".*?/>\n','',s)
s=re.sub(r'(id="wall-t76238".*? d=")[^"]*',r'\1M1051,1089 L1041,1102 L1030,1118 L1023,1136 L1018,1152 L1018,1166 L1024,1180 L1041,1200',s)
s=re.sub(r'(id="wall-t812a6".*? d=")[^"]*',r'\1M1161,1155 L1161,1158 L1156,1178 L1150,1190 L1137,1200',s)
open('out/drawing.svg','w').write(s)
