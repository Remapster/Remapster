p='out/drawing.svg';s=open(p).read()
for a,b in(('d="M1118,860 L1124,860"','d="M1118,854 L1124,854 L1124,860 L1118,860 Z"'),
 ('d="M1118,868 L1124,868"','d="M1118,874 L1118,868 L1124,868 L1124,875"'),
 ('d="M1282,682 L1279,688"','d="M1281,682 L1282,682 L1279,688 L1278,688 Z"'),
 ('d="M1288,685 L1285,691"','d="M1288,685 L1289,685 L1286,691 L1285,691 Z"'),
 ('d="M1121,850 L1121,860"','d="M1121,850 L1121,854"')):
    assert s.count(a)==1,a; s=s.replace(a,b)
a='<path id="wall-7" class="rm-s-wall_built" data-layer="walls" d="M1121,868 L1121,873"/>\n'
assert a in s; s=s.replace(a,'')
open(p,'w').write(s)
