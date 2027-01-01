p="out/drawing.svg"; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r('d="M1280,1165 L1043,1165 L1043,1082 L1005,1082"','d="M1184,1165 L1043,1165 L1043,1082 L1005,1082"')
r('d="M1280,1165 L1280,1139 L1069,1139 L1069,1082"/>','''d="M1201,1139 L1069,1139 L1069,1082"/>
<path id="wall-3" class="rm-s-wall_built" data-layer="walls" d="M1201,1139 L1195,1154 L1184,1165"/>
<path id="wall-4" data-unreached="1" class="rm-s-wall_built" data-layer="walls" d="M1201,1139 L1280,1139 L1280,1165 L1184,1165"/>''')
open(p,"w").write(s)
