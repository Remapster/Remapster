import re
p='out/decor.svg'; s=open(p,encoding='utf-8').read()
new='''<path id="cannon-water" class="rm-f-pond" data-layer="water" d="M1037,1014 L1119,1014 L1119,1034 L1037,1034 Z"/>
<path id="cannon" class="rm-f-paper rm-s-building" data-layer="landmarks" d="M1011,1014 L1062,1014 L1062,1034 L1011,1034 Z"/>
<path id="cannon-tip" class="rm-f-paper rm-s-building" data-layer="landmarks" d="M1119,1014 C1126,1015 1131,1019 1133,1024 C1131,1029 1126,1033 1119,1034 Z"/>
<rect id="cannon-block" class="rm-f-paper rm-s-decoration" data-layer="decorations" x="1069" y="1021" width="12" height="6"/>
<rect id="cannon-block-north" class="rm-f-paper rm-s-decoration" data-layer="decorations" x="1069" y="1007" width="12" height="7"/>
<rect id="cannon-block-south" class="rm-f-paper rm-s-decoration" data-layer="decorations" x="1069" y="1034" width="12" height="7"/>
'''
s,n=re.subn(r'<path id="cannon" [^>]*/>\n<path id="cannon-line" [^>]*/>\n',lambda m:new,s); assert n==1
open(p,'w',encoding='utf-8').write(s)
