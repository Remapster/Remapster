# built version, round r1. ('A',x,y,large) is a clockwise arc of a hall
N,M,S=(960,832),(1088,1088),(896,1152)
R=57
def at(c,x,y): return (c[0]+x,c[1]+y)
def A(c,x,y,large=0,sweep=1): return ('A',c[0]+x,c[1]+y,large,sweep)
def wroom(cy): return [(x,cy+d) for x,d in [(881,6),(875,6),(875,9),(867,9),(867,18),(849,18),(849,9),(840,9),(840,-9),(849,-9),(849,-18),(867,-18),(867,-9),(875,-9),(875,-6),(881,-6)]]
def eroom(cy): return [(2049-x,2*cy-y) for x,y in wroom(cy)]
outer=[(1167,1216),(1172,1216),(1172,1275),(1143,1301),(1030,1301),(1004,1270),(1004,1216),(1009,1216),(1009,1134),at(M,-71,29),at(M,-54,18),A(M,-40,-40)]
outer+=[(1039,1039),(925,1039),(911,1053),(911,1097),A(S,57,0),A(S,0,57),A(S,-57,0),A(S,-15,-55)]
outer+=wroom(1056)+wroom(992)+[(881,878),at(N,-71,29),at(N,-54,18),A(N,18,-54)]
outer+=[at(N,29,-71),(1006,753),(1130,753),(1154,771),(1168,798)]+eroom(864)+eroom(928)
outer+=[(1168,1042),at(M,71,-29),at(M,54,-18),A(M,40,40),A(M,-40,40)]
outer+=[(1039,1137),(1039,1216),(1044,1216),(1044,1248),(1052,1258),(1124,1258),(1132,1248),(1132,1216),(1137,1216)]
inner=[(911,881),(911,995),(925,1009),(1042,1009),at(M,-29,-71),at(M,-18,-54),A(M,40,-40),(1137,1039),(1137,798),(1123,783),(1009,783),at(N,40,-40),A(N,40,40),A(N,-40,40)]
def d(p):
    o=''
    for i,q in enumerate(p):
        if q[0]=='A': o+=f' A{R},{R} 0 {q[3]} {q[4]} {q[1]},{q[2]}'
        else: o+=(' L' if i else 'M')+f'{q[0]},{q[1]}'
    return o
new=f'''<g id="halls" data-name="Halls and ramp">
<path id="floor-1" class="rm-f-floor_built" data-layer="floor-L0" fill-rule="evenodd" d="{d(outer)} Z {d(inner)} Z"/>
<path id="wall-tb7da6" class="rm-s-wall_built" data-layer="walls" d="{d(outer)}"/>
<path id="wall-te8125" class="rm-s-wall_built" data-layer="walls" d="{d(inner)} Z"/>
<path id="wall-1" class="rm-s-wall_built" data-layer="walls" d="M881,1088 L886,1088"/>
<path id="wall-2" class="rm-s-wall_built" data-layer="walls" d="M906,1088 L911,1088"/>
</g>
<g id="passage-177-1" data-name="Passage to map 1">
<path id="floor-2" class="rm-f-floor_built" data-layer="context" d="M1137,1216 L1167,1216 L1167,1176 L1137,1176 Z"/>
</g>
'''
s=open('out/drawing.svg').read(); s=s[:s.index('</defs>')+7]+'\n'+new+'</svg>\n'
open('out/drawing.svg','w').write(s)
