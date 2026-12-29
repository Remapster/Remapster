import re
p='out/drawing.svg'; s=open(p).read()
body='''<g id="west-hall" data-name="West Hall">
<path id="wall-t545e6" class="rm-s-wall_built" data-layer="walls" data-trace="halls" d="M938,995 L918,995 L918,931 L957,931 L957,938 L963,938 L963,970 L957,970 L957,995 L950,995"/>
</g>
<g id="corridor" data-name="Corridor">
<path id="wall-te6d86" class="rm-s-wall_built" data-layer="walls" data-trace="halls" d="M973,1030 L938,1030 L938,995"/>
<path id="wall-tc1502" class="rm-s-wall_built" data-layer="walls" data-trace="halls" d="M950,995 L950,1018 L973,1018"/>
</g>
<g id="main-hall" data-name="Main Hall">
<path id="floor-1" class="rm-f-floor_built" data-layer="floor-L0" d="M918,931 L957,931 L957,938 L963,938 L963,970 L957,970 L957,995 L950,995 L950,1018 L973,1018 L973,1005 L1056,1005 L1056,979 L1062,973 L1076,973 L1082,979 L1082,1005 L1088,1005 L1088,1043 L1037,1043 L1037,1062 L1029,1070 L1019,1070 L1011,1062 L1011,1043 L973,1043 L973,1030 L938,1030 L938,995 L918,995 Z"/>
<path id="floor-2" class="rm-f-floor_built" data-layer="context" d="M1019,1070 L1029,1070 L1029,1104 L1019,1104 Z"/>
<path id="wall-t287a1" class="rm-s-wall_built" data-layer="walls" data-trace="halls" d="M1019,1070 L1011,1062 L1011,1043 L973,1043 L973,1030 M973,1018 L973,1005 L1056,1005 M1082,1005 L1088,1005 L1088,1043 L1037,1043 L1037,1062 L1029,1070"/>
<path id="wall-t1fcac" class="rm-s-wall_built" data-layer="walls" data-trace="halls" d="M1056,1005 L1056,979 L1062,973 L1076,973 L1082,979 L1082,1005"/>
</g>
'''
s=re.sub(r'(</defs>).*?</svg>',lambda m:m[1]+'\n'+body+'</svg>',s,flags=re.S)
open(p,'w').write(s)
