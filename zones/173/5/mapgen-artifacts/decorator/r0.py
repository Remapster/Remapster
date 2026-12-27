import re,json
p='out/decor.svg'; s=open(p).read()
t=open('style/tokens.css').read().strip()
s=re.sub(r'(<style id="rm-tokens">).*?(</style>)',lambda m:m[1]+'\n'+t+'\n'+m[2],s,flags=re.S)
w=re.search(r'<path id="wall-17"[^>]* d="([^"]+)"',open('drawing.svg').read())[1]
s=re.sub(r'(<path id="water\.pool-17"[^>]* d=")[^"]+',lambda m:m[1]+w,s)
s=s.replace('class="rm-f-rock rm-s-detail"','class="rm-f-paper rm-s-decoration"')
T=["M1186,1190 L1184,1173 L1179,1159 L1171,1151",
"M1195,1187 L1196,1173 L1194,1163 L1187,1152 L1176,1143",
"M1202,1184 L1202,1169 L1200,1159 L1194,1148 L1184,1139",
"M1208,1178 L1208,1165 L1206,1155 L1201,1145 L1191,1136",
"M1215,1172 L1214,1161 L1212,1152 L1209,1144",
"M1220,1169 L1219,1158 L1218,1149 L1215,1141",
"M1228,1170 L1228,1157 L1226,1148 L1222,1140",
"M1236,1166 L1237,1156 L1236,1142"]
g='<g id="east-hall" data-name="East Hall">\n'
assert g in s and 'steps.cavern' not in s
s=s.replace(g,g+''.join(f'<path id="steps.cavern-{i}" class="rm-s-stair" data-layer="stairs" d="{d}"/>\n' for i,d in enumerate(T,1)))
open(p,'w').write(s)
