import re
p='out/drawing.svg'; s=open(p).read()
s=re.sub(r'<path id="floor-8".*\n','''<path id="floor-8" data-layer="context" class="rm-f-paper" data-covered="yes" d="M985,1088 L999,1088 L999,1070 L995,1069 L990,1070 L985,1075 Z"/>
<path id="floor-9" data-layer="context" class="rm-f-floor_built" data-covered="yes" d="M985,1075 L990,1070 L995,1069 L999,1070 L999,1054 L985,1054 Z"/>
''',s)
open(p,'w').write(s)
