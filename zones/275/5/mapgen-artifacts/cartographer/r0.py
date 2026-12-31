p='out/drawing.svg'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r('d="M809,1033 L911,1033 L911,1135 L809,1135 Z"','d="M809,1033 L844,1033 L860,1047 L876,1033 L911,1033 L911,1068 L898,1084 L911,1100 L911,1135 L876,1135 L860,1122 L844,1135 L809,1135 L809,1100 L823,1084 L809,1068 Z"')
r('L822,1033 L809,1033 L809,1110 L804,1110','L822,1033 L809,1033 L809,1068 L823,1084 L809,1100 L809,1110 L804,1110')
r('L834,1033 L911,1033 L911,1046','L834,1033 L844,1033 L860,1047 L876,1033 L911,1033 L911,1046')
r('M911,1058 L911,1110"','M911,1058 L911,1068 L898,1084 L911,1100 L911,1110"')
r('L809,1135 L911,1135 L911,1122','L809,1135 L844,1135 L860,1122 L876,1135 L911,1135 L911,1122')
r('<path id="floor-20" class="rm-f-floor_built" data-covered="no" data-layer="context" d="M1072,1171 L1072,1189 L1109,1189 L1109,1171 Z"/>\n','')
r('</g>\n</svg>','</g>\n<g id="lift-shaft" data-name="Lift shaft">\n<path id="wall-lift-shaft" class="rm-s-wall_built" data-layer="walls" data-pit="1" d="M1073,1105 L1223,1105 L1223,1255 L1073,1255 Z"/>\n</g>\n</svg>')
open(p,'w').write(s)
