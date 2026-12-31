p='out/drawing.svg'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r('<path id="floor-3" class="rm-f-floor_built" data-layer="context" d="M1297,887 L1333,887 L1333,905 L1297,905 Z"/>\n','')
r('L1043,1015 L1043,1069"/>\n</g>','L1043,1015 L1043,1069"/>\n<path id="wall-1" class="rm-s-wall_built" data-layer="walls" data-pit="1" d="M1297,821 L1447,821 L1447,971 L1297,971 Z"/>\n</g>')
# floor-4: east point, then west point
r('L1199,1069 L1199,1171 L1189,1171 L1189,1253 L1171,1253','L1199,1069 L1199,1104 L1186,1120 L1199,1136 L1199,1171 L1189,1171 L1189,1253 L1171,1253')
r('L1084,1171 L1033,1171 Z','L1084,1171 L1033,1171 L1033,1136 L1046,1120 L1033,1104 Z')
r('L1033,1069 L1033,1143"','L1033,1069 L1033,1104 L1046,1120 L1033,1136 L1033,1143"')
r('M1199,1094 L1199,1171','M1199,1094 L1199,1104 L1186,1120 L1199,1136 L1199,1171')
open(p,'w').write(s)
