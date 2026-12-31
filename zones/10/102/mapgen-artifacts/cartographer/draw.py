p='out/drawing.svg'
s=open(p).read()
body='''<g id="chamber" data-name="Chamber and hall">
<path id="floor-chamber" class="rm-f-floor_built" data-layer="floor-L0" d="M979,1027 L1069,1027 L1069,1416 L1136,1416 L1136,1640 L912,1640 L912,1416 L979,1416 Z M975,1504 L975,1598 L1073,1598 L1073,1504 Z"/>
<path id="wall-tddbfb" class="rm-s-wall_built" data-layer="walls" d="M979,1027 L979,1416 L912,1416 L912,1640 L1136,1640 L1136,1416 L1069,1416 L1069,1027"/>
</g>
<g id="platform" data-name="Platform">
<path id="floor-platform" class="rm-f-floor_built" data-layer="floor-L1" d="M975,1504 L1073,1504 L1073,1598 L975,1598 Z"/>
<path id="ledge-stairs-west" class="rm-s-wall_built" data-layer="walls" d="M1002,1462 L1002,1504 L975,1504"/>
<path id="ledge-t95b64" class="rm-s-wall_built" data-layer="walls" d="M975,1504 L975,1598 L1073,1598 L1073,1504"/>
<path id="ledge-tdeb31" class="rm-s-wall_built" data-layer="walls" d="M1073,1504 L1046,1504 L1046,1462"/>
</g>
<g id="way-out" data-name="Way to Pso'Xja">
<path id="context-psoxja" class="rm-f-floor_built" data-layer="context" d="M979,1027 L979,940 L1069,940 L1069,1027 Z"/>
</g>
'''
assert '<g id' not in s
open(p,'w').write(s.replace('</svg>',body+'</svg>'))
