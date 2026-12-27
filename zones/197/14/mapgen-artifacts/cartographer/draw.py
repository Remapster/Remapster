import re
p='out/drawing.svg'; s=open(p).read()
s=re.sub(r'<g id="(tunnel|hall-and-chamber)".*?</g>\n','',s,flags=re.S)
N="1280,1049 L1290,1048 L1297,1047 L1304,1045 L1314,1049 L1322,1050"
S="1280,1063 L1290,1062 L1298,1060 L1306,1062 L1314,1063 L1322,1062"
Sr=" L".join(S.split(" L")[::-1])
W="M1322,1050 L1322,1047 L1343,1047 L1347,1052 L1349,1052 C1351,1039 1362,1029 1376,1029 C1391,1029 1403,1041 1403,1056 C1403,1071 1391,1083 1376,1083 C1362,1083 1351,1073 1349,1060 L1347,1060 L1343,1065 L1322,1065 L1322,1062"
g=f'''<g id="tunnel" data-name="Tunnel">
<path id="floor-1" class="rm-f-floor_field" data-layer="context" d="M1280,1049 L1268,1048 L1260,1050 L1248,1048 L1248,1066 L1258,1064 L1268,1061 L1280,1063 Z"/>
<path id="floor-2" class="rm-f-floor_field" data-layer="floor-L0" d="M{N} L{Sr} Z"/>
<path id="wall-tb3621" class="rm-s-wall" data-layer="walls" d="M{N}"/>
<path id="wall-t79cdc" class="rm-s-wall" data-layer="walls" d="M{S}"/>
</g>
<g id="hall-and-chamber" data-name="Hall and Chamber">
<path id="floor-3" class="rm-f-floor_built" data-layer="floor-L0" d="{W} Z"/>
<path id="wall-t808d6" class="rm-s-wall_built" data-layer="walls" d="{W}"/>
</g>
'''
open(p,'w').write(s.replace('</svg>',g+'</svg>'))
