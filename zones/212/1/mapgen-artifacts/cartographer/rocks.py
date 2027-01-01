import re
p='out/drawing.svg'; s=open(p).read()
R=[('wall-6',"1143,1016 1151,1019 1151,1022 1145,1026 1140,1026 1137,1021 1138,1018"),
('wall-7',"1173,1018 1176,1019 1178,1025 1175,1030 1170,1031 1168,1026 1169,1021"),
('wall-8',"1022,1083 1029,1088 1027,1092 1021,1094 1016,1091 1015,1087 1017,1084"),
('wall-9',"900,1209 906,1211 908,1214 906,1217 902,1220 896,1217 893,1214 895,1210")]
assert 'wall-rock' not in s
d=lambda t:"M"+" L".join(t)+" Z"
holes="".join(" "+d(t.split()[::-1]) for _,t in R)   # against the floor's direction: holes
s,n=re.subn(r'(id="floor-1"[^>]* d="[^"]*Z)"',lambda m:m[1]+holes+'"',s); assert n==1
new="\n".join(f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="{d(t.split())}"/>' for i,t in R)
a=s.index('</g>\n<g id="exit-cape-teriggan"'); s=s[:a]+new+"\n"+s[a:]
open(p,'w').write(s)
