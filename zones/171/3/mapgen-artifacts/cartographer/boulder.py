import json
p='out/drawing.svg'; s=open(p).read()
b='M868,1110 L871,1112 L872,1116 L874,1119 L877,1119 L879,1122 L877,1125 L873,1125 L868,1128 L862,1126 L860,1121 L863,1116 L862,1114 L864,1111 Z'
assert b not in s
i=s.index('id="floor-1"'); d=s.index(' d="',i)+4; e=s.index('"',d)
s=s[:e]+' '+b+s[e:]
i=s.index('id="wall-18"'); e=s.index('/>',i)+2
s=s[:e]+'\n<path id="wall-19" data-layer="walls" class="rm-s-wall" d="'+b+'"/>'+s[e:]
open(p,'w').write(s)
