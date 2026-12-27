p='out/drawing.svg'
s=open(p).read()
OUT="1076,1037 L1076,1046 L1066,1058 L1056,1069 L1044,1075 L1011,1075 L1004,1074 L992,1068 L977,1056 L974,1042 L973,1001 L985,986 L995,977 L1006,973 L1046,972 L1058,982 L1066,989 L1073,999 L1076,1011"
RING="M1020,1005 L1013,1008 L1008,1013 L1005,1020 L1005,1028 L1010,1038 L1021,1043 L1028,1043 L1035,1040 L1041,1031 L1042,1022 L1040,1015 L1035,1009 L1028,1005 Z"
g=f'''<g id="spiral-ramp" data-name="Spiral Ramp">
<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" d="M1088,1037 L{OUT} L1088,1011 Z"/>
<path id="wall-tb3560" class="rm-s-wall" data-layer="walls" d="M1088,1037 L{OUT} L1088,1011"/>
</g>
<g id="shaft" data-name="Shaft">
<path id="floor-2" class="rm-f-floor_built" data-layer="floor-L0" d="{RING}"/>
<path id="wall-t69881" class="rm-s-wall_built" data-layer="walls" d="{RING}"/>
</g>
<g id="foot-passage" data-name="Foot Passage">
<path id="floor-3" class="rm-f-floor_field" data-layer="context" d="M1088,1011 L1124,1011 L1124,1037 L1088,1037 Z"/>
</g>
'''
i=s.index('</defs>')+7
s=s[:i]+'\n'+g+'</svg>\n'
open(p,'w').write(s)
