p='out/drawing.svg'; s=open(p).read()
P=["M942,1096 L973,1096","M930,1109 L930,1134","M942,1128 L958,1128","M962,1208 L981,1208 L981,1211","M912,1308 L925,1308","M867,1146 L867,1158","M944,1318 L944,1327","M920,1141 L930,1141","M955,1090 L955,1096","M962,1211 L962,1224 L974,1224","M866,1090 L878,1090","M872,1086 L872,1096","M946,1179 L955,1179 L955,1173","M936,1307 L946,1307","M946,1304 L946,1314","M846,1102 L856,1102 L856,1109"]
import re
n=max(int(x) for x in re.findall(r'id="[a-z]+-(\d+)"',s))
t=''.join(f'<path id="wall-{n+1+i}" class="rm-s-wall_built" data-layer="walls" d="{d}"/>\n' for i,d in enumerate(P))
a='<path id="wall-15" '
assert s.count(a)==1
open(p,'w').write(s.replace(a,t+a)); print(t)
