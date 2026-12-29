import re,json
p='out/drawing.svg';s=open(p).read()
def get(i): return re.search(rf'<path id="{i}"[^>]*? d="([^"]*)"/>\n?',s)
w7,w8=get('wall-7'),get('wall-8')
d8=w8[1]; assert d8.startswith('M1140,1127 L1141,1128 ') and w7[1].endswith('L1113,1099')
new=w7[1]+' L1121,1101 L1132,1102 L1137,1108 L1140,1117 L1140,1127 '+d8[len('M1140,1127 L1141,1128 '):]+' L1486,948 L1492,943 L1504,941 L1514,937 L1516,931 L1516,915 L1517,900 L1516,889'
s=s.replace(w8[0],'').replace(w7[1],new)
o=get('wall-16')[1]
n='M1359,1256 L1363,1263 L1361,1270 L1361,1287 L1362,1289 L1367,1292 L1368,1295 L1378,1298 L1384,1295 L1385,1292 L1391,1288 L1392,1272 L1389,1265 L1391,1259 L1391,1246 L1387,1237 L1379,1233 L1374,1233 L1364,1238 L1360,1241'
s=s.replace(o,n)
ids=max(int(x) for x in re.findall(r'id="wall-(\d+)"',s));out=''
for d in ['M1104,1108 L1110,1110 L1114,1113 L1124,1115 L1127,1126 L1133,1132 L1134,1141',
 'M1497,974 L1499,964 L1500,957 L1510,954 L1521,951',
 'M941,1123 L950,1125 L953,1132 L956,1138 L954,1145 L946,1149 L937,1147 L932,1140 L932,1130 L935,1125 Z']:
    ids+=1;out+=f'<path id="wall-{ids}" class="rm-s-wall" data-layer="walls" data-unreached="1" d="{d}"/>\n';print(ids,d)
m=get('wall-23');s=s.replace(m[0],m[0].rstrip('\n')+'\n'+out);open(p,'w').write(s)
