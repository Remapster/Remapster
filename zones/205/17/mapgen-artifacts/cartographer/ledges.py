p='out/drawing.svg';s=open(p).read()
L={"ledge-3":"M1222,1254 L1236,1255 L1242,1259 L1249,1261 L1256,1260 L1260,1255 L1257,1247 L1255,1238 L1255,1228",
"ledge-4":"M1344,1178 L1326,1177 L1318,1173 L1311,1171 L1303,1172 L1300,1176 L1302,1182 L1304,1190 L1305,1204",
"ledge-5":"M1250,1186 L1256,1179 L1260,1170 L1262,1159 L1268,1155 L1273,1151 L1279,1146 L1284,1143",
"ledge-6":"M1306,1247 L1303,1254 L1300,1262 L1298,1272 L1292,1275 L1287,1280 L1280,1285 L1276,1287"}
assert 'ledge-3' not in s
new="".join(f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="{d}"/>\n' for i,d in L.items())
i=s.rindex("</g>");s=s[:i]+new+s[i:]
open(p,'w').write(s)
