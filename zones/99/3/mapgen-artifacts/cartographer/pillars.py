p='out/drawing.svg'; s=open(p).read()
A="M988,1184 L991,1178 L995,1177 L1000,1178 L1002,1184 L1001,1187 L997,1190 L993,1190 L990,1187 Z"
B="M1049,1128 L1051,1121 L1055,1120 L1060,1121 L1062,1127 L1061,1130 L1058,1133 L1053,1133 L1050,1130 Z"
old="A15,15 0 1 0 1009,1152 Z"
assert s.count(old)==1
s=s.replace(old,old+" "+A+" "+B)
c='<circle id="wall-1"'
assert s.count(c)==1
for i,d in (("wall-t5abdb",A),("wall-t730b8",B)):
    s=s.replace(c,f'<path id="{i}" data-layer="walls" class="rm-s-wall_built" d="{d}"/>\n'+c)
open(p,'w').write(s)
