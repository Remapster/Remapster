p='out/drawing.svg'
s=open(p).read()
W='class="rm-s-wall_built" data-layer="walls"'
body=f'''<g id="hall" data-name="Hall">
<path id="floor-main" class="rm-f-floor_built" data-layer="floor-L0" d="M1043,1065 L1043,1043 L992,1043 L992,1005 L998,1005 L998,979 L1005,973 L1017,973 L1024,979 L1024,1005 L1107,1005 L1107,1018 L1130,1018 L1130,995 L1123,995 L1123,970 L1117,970 L1117,938 L1123,938 L1123,931 L1163,931 L1163,995 L1142,995 L1142,1030 L1107,1030 L1107,1043 L1069,1043 L1069,1065 Z"/>
<path id="floor-south-exit" class="rm-f-floor_built" data-layer="context" d="M1048,1065 L1064,1065 L1064,1097 L1048,1097 Z"/>
<path id="wall-t95de6" {W} d="M1048,1065 L1043,1065 L1043,1043 L992,1043 L992,1005 L998,1005 L998,979"/>
<path id="wall-t3c143" {W} d="M998,979 L1005,973 L1017,973 L1024,979 L1024,1005 L1107,1005 L1107,1018"/>
<path id="wall-hall-south-east" {W} d="M1107,1030 L1107,1043 L1069,1043 L1069,1065 L1064,1065"/>
</g>
<g id="passage" data-name="Passage">
<path id="wall-tc1cc6" {W} d="M1107,1018 L1130,1018 L1130,995"/>
<path id="wall-tbeaf4" {W} d="M1142,995 L1142,1030 L1107,1030"/>
</g>
<g id="north-east-room" data-name="North-East Room">
<path id="wall-t75c2e" {W} d="M1130,995 L1123,995 L1123,970 L1117,970 L1117,938 L1123,938 L1123,931 L1163,931 L1163,995 L1142,995"/>
</g>
'''
assert 'id="hall"' not in s
open(p,'w').write(s.replace('</svg>',body+'</svg>'))
