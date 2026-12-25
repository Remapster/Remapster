import re
p='out/drawing.svg'; s=open(p).read()
def r(a,b,n):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
# gate at F-8, floor and wall
r('L790,1043 L851,1043','L790,1043 L822,1043 L822,1050 L826,1050 L826,1043 L851,1043',2)
r('L851,1069 L790,1069','L851,1069 L826,1069 L826,1062 L822,1062 L822,1069 L790,1069',2)
# door of the trap room
r('L1178,1043 L1178,1006','L1180,1043 L1180,1040 L1178,1040 L1178,1006',2)
r('L1190,1043 L1194,1043','L1190,1040 L1188,1040 L1188,1043 L1194,1043',2)
# hall west wall: the two bumps are gone
r('M923,1048 L927,1043 L925,1038 L918,1037','M912,1041 L918,1037',1)
r('L918,1037 L925,1038 L927,1043 L923,1048 L911,1050','L918,1037 L912,1041 L911,1050',1)
r('L918,1074 L925,1073 L927,1069 L923,1064 L911,1062','L918,1074 L912,1070 L911,1062',1)
r('M911,1062 L923,1064 L927,1069 L925,1073 L918,1074','M911,1062 L912,1070 L918,1074',1)
# pillars gone
for i in ('wall-8','wall-11','wall-td1cc6','wall-teba81'):
    s,n=re.subn(r'<path id="%s" [^>]*/>\n'%i,'',s); assert n==1,i
F='class="rm-f-floor_built"'; W='data-layer="walls" class="rm-s-wall_built"'; H='data-layer="walls-hidden" class="rm-s-wall_built"'
r('<g id="ways-on" data-name="Ways On">\n','''<g id="ways-on" data-name="Ways On">
<path id="floor-3" data-layer="context" %s d="M896,858 L864,858 L864,870 L896,870 Z"/>
<path id="floor-4" data-layer="context" %s d="M1280,986 L1312,986 L1312,998 L1280,998 Z"/>
<path id="floor-5" data-layer="context" %s d="M1152,1306 L1174,1306 L1174,1318 L1152,1318 Z"/>
<path id="floor-6" data-layer="context" %s d="M1178,1344 L1178,1376 L1190,1376 L1190,1344 Z"/>
'''%(F,F,F,F),1)
s=s.replace('</svg>','''<g id="pit-and-tunnel" data-name="Pit and Tunnel">
<path id="floor-7" data-layer="floor-L0" %s d="M1178,1056 L1190,1056 L1190,1344 L1178,1344 Z"/>
<path id="wall-te142c" %s d="M1178,1069 L1178,1344"/>
<path id="wall-t0fa1d" %s d="M1190,1069 L1190,1344"/>
<path id="wall-t496a6" %s d="M1178,1069 L1178,1056 L1190,1056 L1190,1069"/>
<path id="wall-t4541b" %s d="M1172,1043 L1172,1069"/>
</g>
<g id="trap-room" data-name="Trap Room">
<path id="floor-8" data-layer="floor-L1" %s d="M1168,1043 L1194,1043 L1194,1069 L1168,1069 Z"/>
</g>
</svg>'''%(F,W,W,H,H,F))
open(p,'w').write(s)
