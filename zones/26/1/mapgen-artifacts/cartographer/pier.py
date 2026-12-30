p='out/drawing.svg'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('points="1318,1203 1315,1182 1318,1164 1317,1140 1318,1120"/>','points="1318,1203 1315,1182 1318,1164 1318,1155 1317,1140 1317,1132 1318,1120"/>')
r('L1318,1164 L1317,1140 L1304,1128','L1318,1164 L1318,1155 L1317,1140 L1304,1128')
r('L1318,1120 L1317,1140 L1318,1164','L1318,1120 L1317,1132 L1321,1130 L1325,1131 L1328,1136 L1328,1155 L1318,1155 L1318,1164')
r('<polyline id="wall-t8f0cb"','''<polyline id="wall-25" data-layer="walls" class="rm-s-wall_built" points="1318,1155 1328,1155 1328,1136"/>
<polyline id="wall-26" data-layer="walls" class="rm-s-wall" points="1328,1136 1325,1131 1321,1130 1317,1132"/>
<polyline id="wall-t8f0cb"''')
open(p,'w').write(s)
