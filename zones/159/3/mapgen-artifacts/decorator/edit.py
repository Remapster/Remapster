import json
p='out/decor.svg'; s=open(p).read()
a='M1107,1005 L1107,1037 L1109,1051 L1114,1060 L1122,1069 L1131,1076 L1141,1079 L1152,1080 L1163,1079 L1173,1076 L1182,1069 L1190,1060 L1195,1051 L1197,1037 L1197,1005 L1184,1005'
b='M1107,1005 L1101,1005 L1101,1050 L1128,1078 L1140,1083 L1166,1083 L1178,1078 L1205,1050 L1205,1005 L1184,1005'
assert s.count(a)==1
open(p,'w').write(s.replace(a,b))
p='out/labels.json'; d=json.load(open(p))
l=d['labels'][0]; assert l['id'].endswith('z4f6')
l['anchor']['map']=[755,941]
l['note']="gamemap: printed at (508, 968), on two lines. One line here, as a grid line (y 960) would run through two (N-05). The arrow starts where the drawn way ends, after its first bend (west-exit-way-shorter); the label stands at the arrow's head."
json.dump(d,open(p,'w'),indent=2)
