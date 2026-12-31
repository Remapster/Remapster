import re
p='out/drawing.svg'; s=open(p).read()
F='class="rm-f-floor_built"'
hall=f'''<g id="hall" data-name="Corridor">
<path id="floor-1" {F} data-layer="floor-L0" d="M1073,1010 L1216,1010 L1216,1038 L1073,1038 Z"/>
<path id="floor-3" {F} data-layer="context" d="M1216,1010 L1258,1010 L1258,1038 L1216,1038 Z"/>
<path id="wall-1" class="rm-s-wall_built" data-layer="walls" d="M1216,1010 L1073,1010 A51,51 0 1 0 1073,1038 L1216,1038"/>
<path id="wall-9" class="rm-s-wall_built" data-layer="walls" d="M1216,1010 L1216,1015"/>
<path id="wall-10" class="rm-s-wall_built" data-layer="walls" d="M1216,1038 L1216,1033"/>
</g>
'''
s,n=re.subn(r'<g id="hall".*?</g>\n',lambda m:hall,s,flags=re.S); assert n==1
open(p,'w').write(s)
