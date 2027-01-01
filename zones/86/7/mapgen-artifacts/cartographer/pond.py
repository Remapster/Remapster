# Cuts the pond of I-8 out of floor-1 and adds its two shores. Runs once on the r0 input.
f='out/drawing.svg'; s=open(f).read()
W="1100,1074 1099,1066 1099,1060 1101,1056 1106,1053 1112,1053"   # west and north shore, pillar to cave wall
E="1117,1059 1115,1066 1111,1072 1107,1076"                       # south-east shore, cave wall to pillar
d=lambda t:'M'+' L'.join(t.split())
import sys
assert 'data-landing' not in s
# the pond touches the pillar and the cave wall, so the floor becomes one ring with a gap there
outer_a="L1101,1044 L1112,1053 L1117,1059 L1120,1066"
assert s.count(outer_a)==2
hole=" M1074,1082 L1078,1079 L1086,1075 L1100,1074 L1107,1076 L1111,1081 L1110,1091 L1104,1100 L1095,1102 L1089,1103 L1081,1102 L1075,1090Z"
assert s.count(hole)==1
w=W.split(); e=E.split()
pillar_back="1111,1081 1110,1091 1104,1100 1095,1102 1089,1103 1081,1102 1075,1090 1074,1082 1078,1079 1086,1075 1100,1074".split()
# wall to 1112,1053, west shore to the pillar, round the pillar, east shore back to the wall
run=["1101,1044"]+w[::-1]+pillar_back[::-1][1:]+e[::-1]+["1120,1066"]
i=s.index('id="floor-1"'); j=s.index('/>',i)
fl=s[i:j].replace(outer_a,' '.join('L'+p for p in run)).replace(hole,'')
s=s[:i]+fl+s[j:]
new=''.join(f'<path id="{n}" class="rm-s-water_edge" data-layer="walls" data-landing="1" d="{d(t)}"/>\n' for n,t in(("wall-1",W),("wall-2",E)))
k=s.rindex('</g>'); s=s[:k]+new+s[k:]
open(f,'w').write(s)
