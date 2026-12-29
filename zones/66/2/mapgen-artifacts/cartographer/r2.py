import re,json
s=open('out/drawing.svg').read()
s=re.sub(r'<path id="wall-6"[^>]*/>','<path id="wall-6" data-layer="walls" class="rm-s-wall" d="M1226,1059 L1227,1053 L1229,1047 L1231,1041 L1238,1039 L1242,1035 L1246,1034 L1251,1037 L1255,1041 L1259,1047"/>',s)
s=s.replace('<g id="pit" data-name="Pit">','<g id="pond" data-name="Pond">')
for i in (2,3,4): s=s.replace(f'id="floor-{i}" data-layer="context"',f'id="floor-{i}" data-layer="context" data-covered="yes"')
for i in range(5,15): s=s.replace(f'id="floor-{i}" data-layer="floor-L1" class="rm-f-floor_field"',f'id="floor-{i}" data-layer="floor-L1" class="rm-f-floor_built"')
open('out/drawing.svg','w').write(s)
