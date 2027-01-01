import sys,re
v=sys.argv[1];t=open('scratch/r1base.svg').read()
top=1172
strip=f'M1379,1228 L1376,{top} L1475,{top} L1478,1228 Z'
new=''
if v=='A': new=f'<path id="floor-5" class="rm-f-floor_built" data-layer="context" d="{strip}"/>'
if v=='B': new=(f'<path id="floor-5" class="rm-f-floor_built" data-layer="floor-L1" d="{strip}"/>'
  f'<path id="wall-2" class="rm-s-wall_built" data-layer="walls" d="M1379,1228 L1376,{top}"/><path id="wall-3" class="rm-s-wall_built" data-layer="walls" d="M1478,1228 L1475,{top}"/>')
if v=='C': new=(f'<path id="floor-5" class="rm-f-floor_built" data-layer="floor-L1" d="M1379,1228 L1378,1200 L1477,1200 L1478,1228 Z"/>'
  f'<path id="floor-6" class="rm-f-floor_built" data-layer="context" d="M1378,1200 L1375,1160 L1474,1160 L1477,1200 Z"/>'
  f'<path id="wall-2" class="rm-s-wall_built" data-layer="walls" d="M1379,1228 L1378,1200"/><path id="wall-3" class="rm-s-wall_built" data-layer="walls" d="M1478,1228 L1477,1200"/>')
i=t.index('<path id="wall-t76693"'); t=t[:i]+new+'\n'+t[i:]
t=re.sub(r'<path id="wall-1" .*?/>\n?','',t)
open('out/drawing.svg','w').write(t)
