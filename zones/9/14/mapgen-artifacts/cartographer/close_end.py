import json
p="out/drawing.svg"; s=open(p).read()
f='<path id="floor-9" class="rm-f-floor_built" data-layer="context" d="M1280,1139 L1314,1139 L1314,1165 L1280,1165 Z"/>\n'
w='d="M1280,1139 L1069,1139 L1069,1082"'
assert s.count(f)==1 and s.count(w)==1
s=s.replace(f,"").replace(w,'d="M1280,1165 L1280,1139 L1069,1139 L1069,1082"')
open(p,"w").write(s)
