p='out/drawing.svg'
s=open(p).read()
N=[(408,782),(590,782),(590,798),(597,811),(635,811),(642,798),(642,782),(846,782),(846,798),(853,811),(891,811),(898,798),(898,782),(1102,782),(1102,798),(1109,811),(1147,811),(1154,798),(1154,782),(1181,782),(1239,680),(1351,616),(1380,616),(1380,639),(1389,656),(1441,656),(1450,639),(1450,616),(1479,616),(1591,680),(1655,792),(1655,821),(1632,821),(1615,830),(1615,856)]
S=[(x,1712-y) for x,y in N]
d=lambda a:'M'+' L'.join('%d,%d'%q for q in a)
new='''<g id="cloister" data-name="Cloister of Frost">
<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" d="%sZ"/>
<path id="floor-3" class="rm-f-floor_built" data-layer="floor-L0" d="M1385,743 L1445,743 L1497,773 L1527,826 L1527,886 L1497,939 L1445,969 L1385,969 L1333,939 L1303,886 L1303,826 L1333,773Z"/>
<path id="floor-2" class="rm-f-floor_field" data-layer="context" d="M408,782 L348,782 L348,948 L390,948 L408,930Z"/>
<path id="wall-1" class="rm-s-wall" data-layer="walls" d="%s"/>
<path id="wall-2" class="rm-s-wall" data-layer="walls" d="%s"/>
</g>
</svg>'''%(d(N+S[-2::-1]),d(N),d(S))
import re
s=re.sub(r'(<g id="cloister".*)?</svg>\s*$',lambda m:new+'\n',s,flags=re.S)
open(p,'w').write(s)
