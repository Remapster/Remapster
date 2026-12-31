import re
p='out/drawing.svg'; s=open(p).read()
assert s.count(' data-pit="1"')==1
s=s.replace(' data-pit="1"','')
P={
'pond-e9':'M651,1183 L645,1171 L642,1161 L628,1158 L621,1152 L623,1146 L637,1136 L646,1121 L659,1108 L664,1098 L672,1094 L677,1096 L682,1102 L690,1108 L691,1113 L697,1119 L687,1125 L680,1134 L676,1146 L667,1159 Z',
'pond-f9':'M776,1186 L782,1196 L792,1203 L796,1209 L802,1210 L808,1206 L813,1196 L826,1183 L831,1171 L834,1165 L849,1158 L851,1152 L848,1147 L833,1144 L828,1138 L827,1133 L822,1122 L813,1131 L806,1146 L797,1160 L790,1173 Z',
'pond-i6':'M1152,763 L1154,759 L1178,740 L1208,738 L1222,743 L1224,749 L1214,762 L1203,768 L1197,777 L1190,788 L1178,798 L1164,798 L1156,793 L1160,787 L1170,780 L1170,775 L1166,769 L1159,763 Z',
'pond-j9':'M1342,1157 L1328,1175 L1314,1181 L1284,1183 L1274,1177 L1272,1171 L1286,1154 L1294,1151 L1300,1145 L1303,1136 L1318,1122 L1332,1121 L1340,1126 L1336,1133 L1326,1140 L1326,1145 L1330,1151 L1337,1157 Z',
'pond-d10':'M524,1294 L522,1289 L516,1286 L513,1293 L511,1302 L515,1311 Z'}
s=re.sub(r'(id="floor-1"[^>]*? d="[^"]+)"',lambda m:m.group(1)+' '+' '.join(P.values())+'"',s)
def line(i):return f'<path id="{i}" class="rm-s-water_edge" data-layer="walls" data-landing="1" d="{P[i]}"/>\n'
s=s.replace('</g>\n<g id="west-pool"',''.join(line(i) for i in list(P)[:4])+'</g>\n<g id="west-pool"')
s=s.replace('</g>\n<g id="east-passage"',line('pond-d10')+'</g>\n<g id="east-passage"')
open(p,'w').write(s)
