import re
p='out/drawing.svg'; s=open(p).read(); i=s.index('</defs>')+7
arc="M1088,1037 L1075,1037 A53,53 0 1 1 1075,1011 L1088,1011"
hole="M1005,1024 A19,19 0 1 0 1043,1024 A19,19 0 1 0 1005,1024 Z"
g=f'''
<g id="spiral-ramp" data-name="Spiral Ramp">
<path id="floor-1" class="rm-f-floor_built" data-layer="floor-L0" d="{arc} Z {hole}"/>
<path id="wall-tb3560" class="rm-s-wall_built" data-layer="walls" d="{arc}"/>
</g>
<g id="shaft" data-name="Shaft">
<path id="wall-t69881" class="rm-s-wall_built" data-layer="walls" data-hole="1" d="{hole}"/>
</g>
<g id="foot-passage" data-name="Foot Passage">
<path id="floor-3" class="rm-f-floor_built" data-layer="context" d="M1088,1011 L1124,1011 L1124,1037 L1088,1037 Z"/>
</g>
</svg>
'''
open(p,'w').write(s[:i]+g)
