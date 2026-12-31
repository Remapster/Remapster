p='out/drawing.svg'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
# coast jog
r("L746,1350 L737,1356 L707,1359 L700,1358 L700,1352 L686,1362 L688,1380","L746,1350 L737,1356 L720,1356 L704,1355 L690,1356 L684,1362 L684,1371 L688,1380")
# ravine as pit
L=s.split('\n')
L=[l for l in L if 'id="floor-19"' not in l and 'id="wall-20"' not in l]
s='\n'.join(L)
r('id="wall-61" class="rm-s-wall" data-layer="walls" data-unreached="1"','id="wall-61" class="rm-s-wall" data-layer="walls" data-pit="1"')
r("L1203,1100 L1205,1102 L1207,1100 L1219,1100","L1203,1100 L1219,1100")
r('L1231,1074 L1236,1071 L1240,1065"/>','L1231,1074 L1236,1071 L1240,1065 L1267,1068 Z"/>')
# crossing shores
r('L847,580 L858,592 L867,592 L871,590 L885,590 L892,592"/>','''L847,580 L850,583"/>
<path id="wall-65" class="rm-s-water_edge" data-layer="walls" data-landing="1" d="M850,583 L858,592 L867,592 L871,590 L885,590"/>
<path id="wall-66" class="rm-s-wall" data-layer="walls" d="M885,590 L892,592"/>''')
r('L1115,814 L1129,816 L1131,818 L1141,818 L1158,814 L1164,810"/>','''L1115,814 L1129,816"/>
<path id="wall-67" class="rm-s-water_edge" data-layer="walls" data-landing="1" d="M1129,816 L1131,818 L1141,818 L1146,817"/>
<path id="wall-68" class="rm-s-wall" data-layer="walls" d="M1146,817 L1158,814 L1164,810"/>''')
# the same end points in the floors
r('L847,580 L858,592','L847,580 L850,583 L858,592')
r('L1141,818 L1158,814','L1141,818 L1146,817 L1158,814')
open(p,'w').write(s)
