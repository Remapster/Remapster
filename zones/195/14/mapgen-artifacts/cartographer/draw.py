import re
p='out/drawing.svg'; s=open(p).read()
s=re.sub(r'<g id="chamber".*</g>\n','',s,flags=re.S)
A='A30 30 0 1 0 1406 1637'
g=f'''<g id="chamber" data-name="Round chamber">
<path id="floor-1" class="rm-f-floor_built" data-layer="floor-L0" d="M1406,1627 {A} L1409,1637 L1411,1643 L1431,1643 L1431,1621 L1411,1621 L1409,1627 Z"/>
<path id="wall-t0874f" class="rm-s-wall_built" data-layer="walls" d="M1431,1627 L1431,1621 L1411,1621 L1409,1627 L1406,1627 {A} L1409,1637 L1411,1643 L1431,1643 L1431,1637"/>
</g>
<g id="tunnel" data-name="Rock tunnel">
<path id="floor-2" class="rm-f-floor_field" data-layer="floor-L0" d="M1431,1627 L1435,1623 L1445,1623 L1452,1625 L1472,1625 L1472,1639 L1459,1639 L1453,1641 L1443,1641 L1435,1640 L1431,1637 Z"/>
<path id="wall-1" class="rm-s-wall" data-layer="walls" d="M1431,1627 L1435,1623 L1445,1623 L1452,1625 L1472,1625"/>
<path id="wall-t417aa" class="rm-s-wall" data-layer="walls" d="M1472,1639 L1459,1639 L1453,1641 L1443,1641 L1435,1640 L1431,1637"/>
<path id="floor-3" class="rm-f-floor_field" data-layer="context" d="CTX"/>
</g>
'''
import sys
g=g.replace('CTX',sys.argv[1])
open(p,'w').write(s.replace('</svg>',g+'</svg>'))
