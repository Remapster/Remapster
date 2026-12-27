import re
p='out/drawing.svg'; s=open(p).read()
s=s[:s.index('</defs>')+7]
B,F='rm-f-floor_built','rm-f-floor_field'
s+='''
<g id="chamber" data-name="Round chamber">
<path id="floor-1" class="rm-f-floor_built" data-layer="floor-L0" d="M633,1500 A26,26 0 1 0 633,1508 Z"/>
<path id="wall-te139d" class="rm-s-wall_built" data-layer="walls" d="M633,1500 A26,26 0 1 0 633,1508"/>
</g>
<g id="anteroom" data-name="Anteroom">
<path id="floor-2" class="rm-f-floor_built" data-layer="floor-L0" d="M633,1500 L640,1496 L662,1496 L662,1512 L640,1512 L633,1508 Z"/>
<path id="wall-t0003c" class="rm-s-wall_built" data-layer="walls" d="M633,1500 L640,1496 L662,1496 L662,1499"/>
<path id="wall-1" class="rm-s-wall_built" data-layer="walls" d="M633,1508 L640,1512 L662,1512 L662,1509"/>
</g>
<g id="tunnel" data-name="Cave tunnel">
<path id="floor-3" class="rm-f-floor_field" data-layer="floor-L0" d="M662,1496 L669,1498 L676,1494 L687,1496 L704,1496 L704,1511 L688,1511 L680,1508 L673,1512 L662,1512 Z"/>
<path id="floor-4" class="rm-f-floor_field" data-layer="context" d="M704,1496 L722,1497 L740,1496 L740,1511 L722,1510 L704,1511 Z"/>
<path id="wall-2" class="rm-s-wall" data-layer="walls" d="M662,1496 L669,1498 L676,1494 L687,1496 L704,1496"/>
<path id="wall-3" class="rm-s-wall" data-layer="walls" d="M662,1512 L673,1512 L680,1508 L688,1511 L704,1511"/>
</g>
</svg>
'''
open(p,'w').write(s)
