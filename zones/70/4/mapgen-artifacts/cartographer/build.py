p='out/drawing.svg'; s=open(p).read()
W='class="rm-s-wall_built" data-layer="walls"'
F='class="rm-f-floor_built" data-layer="floor-L0"'
g=f'''<g id="entrance-hall" data-name="Entrance Hall">
<path id="floor-1" {F} d="M1031,966 L1043,966 L1050,973 L1050,992 L1088,992 L1088,1030 L1005,1030 L1005,1056 L998,1062 L986,1062 L979,1056 L979,1030 L973,1030 L973,992 L1024,992 L1024,973 Z"/>
<path id="floor-2" class="rm-f-floor_built" data-layer="context" d="M1031,932 L1043,932 L1043,966 L1031,966 Z"/>
<path id="wall-t0d06f" {W} d="M1031,966 L1024,973 L1024,992 L973,992 L973,1030 L979,1030 L979,1056 L986,1062 L998,1062 L1005,1056 L1005,1030 L1088,1030 L1088,1018 M1088,1005 L1088,992 L1050,992 L1050,973 L1043,966"/>
<path id="wall-1" {W} d="M1014,1030 L1014,1018 L1018,1014 L1056,1014 L1060,1018 L1088,1018"/>
</g>
<g id="corridor" data-name="Corridor">
<path id="floor-3" {F} d="M1088,1005 L1123,1005 L1123,1040 L1110,1040 L1110,1018 L1088,1018 Z"/>
<path id="wall-tc82da" {W} d="M1088,1005 L1123,1005 L1123,1040"/>
<path id="wall-t26522" {W} d="M1110,1040 L1110,1018 L1088,1018"/>
</g>
<g id="east-room" data-name="East Room">
<path id="floor-4" {F} d="M1104,1040 L1143,1040 L1143,1104 L1104,1104 L1104,1098 L1098,1098 L1098,1066 L1104,1066 Z"/>
<path id="wall-t2075e" {W} d="M1123,1040 L1143,1040 L1143,1104 L1104,1104 L1104,1098 L1098,1098 L1098,1066 L1104,1066 L1104,1040 L1110,1040"/>
</g>
'''
open(p,'w').write(s[:s.index('</defs>')+7]+'\n'+g+'</svg>\n')
