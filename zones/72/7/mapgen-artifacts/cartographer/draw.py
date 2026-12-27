p='out/drawing.svg'
s=open(p).read()
head=s[:s.index('</defs>')+7]
W='class="rm-s-wall_built" data-layer="walls"'
F='class="rm-f-floor_built"'
body=f'''
<g id="arrival-hall" data-name="Arrival hall">
<path id="floor-1" {F} data-layer="floor-L0" d="M929,961 L939,971 L964,971 L964,963 L1021,963 L1021,1085 L964,1085 L964,1077 L939,1077 L929,1087 A87,87 0 0 1 909,1058 A87,87 0 0 1 902,1024 A87,87 0 0 1 909,990 A87,87 0 0 1 929,961 Z"/>
<path id="wall-tfc815" {W} d="M929,961 L939,971 L964,971 L964,963 L1021,963 L1021,1012"/>
<path id="wall-t70d6d" {W} d="M929,1087 L939,1077 L964,1077 L964,1085 L1021,1085 L1021,1036"/>
<path id="wall-1" {W} d="M929,961 A87,87 0 0 0 909,990 A87,87 0 0 0 902,1024 A87,87 0 0 0 909,1058 A87,87 0 0 0 929,1087"/>
<path id="ledge-t2edbc" {W} d="M964,971 L964,1005 L953,1005 A19,19 0 0 0 953,1043 L964,1043 L964,1077"/>
</g>
<g id="corridor" data-name="Corridor to Caedarva Mire">
<path id="floor-2" {F} data-layer="floor-L0" d="M1021,1012 L1140,1012 L1140,972 L1112,972 L1112,948 L1164,948 L1164,1036 L1021,1036 Z"/>
<path id="floor-3" {F} data-layer="context" data-covered="no" d="M1112,948 L1080,948 L1080,972 L1112,972 Z"/>
<path id="wall-te796e" {W} d="M1021,1012 L1140,1012 L1140,972 L1112,972"/>
<path id="wall-t678aa" {W} d="M1021,1036 L1164,1036 L1164,948 L1112,948"/>
<path id="wall-5" {W} d="M1120,948 L1120,955"/>
<path id="wall-6" {W} d="M1120,972 L1120,965"/>
<path id="wall-tddeb7" {W} d="M1056,1012 L1056,1019"/>
<path id="wall-t38a9a" {W} d="M1056,1036 L1056,1029"/>
<path id="wall-2" {W} d="M1120,1012 L1120,1019"/>
<path id="wall-3" {W} d="M1120,1036 L1120,1029"/>
<path id="wall-t3b824" {W} d="M1140,992 L1147,992"/>
<path id="wall-4" {W} d="M1164,992 L1157,992"/>
</g>
</svg>
'''
open(p,'w').write(head+body)
