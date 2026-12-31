import re
p='out/drawing.svg'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
# floor-1 ends at the door, x 1216
rep("L1130,1039 L1078,1039 A56,56 0 0 1 968,1024 A56,56 0 0 1 1078,1009 L1130,1009 L1258,1009","L1216,1039 L1216,1009 L1258,1009")
rep('1258,1039 L1130,1039"/>','1258,1039 L1216,1039"/>')
rep('d="M1130,1009 L1258,1009','d="M1216,1009 L1258,1009')
a=s.index('<g id="spiral-stairs"'); b=s.index('</g>',a)+5
s=s[:a]+'''<g id="west-door" data-name="West Door">
<path id="wall-20" class="rm-s-wall_built" data-layer="walls" d="M1216,1009 L1216,1015"/>
<path id="wall-21" class="rm-s-wall_built" data-layer="walls" d="M1216,1039 L1216,1033"/>
<path id="floor-5" class="rm-f-floor_built" data-layer="context" d="M1216,1009 L1174,1009 L1174,1039 L1216,1039 Z"/>
</g>
'''+s[b:]
open(p,'w').write(s)
