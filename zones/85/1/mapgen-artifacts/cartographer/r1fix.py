P='out/drawing.svg'; s=open(P).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
rep('d="M530,1053 L536,1056 L550','d="M532,1054 L536,1056 L550')
rep('L1190,1313 L1202,1321"','L1190,1313 L1200,1320"')
rep('d="M1231,1426 L1240,1434','d="M1233,1428 L1240,1434')
i=s.index('<path id="wall-37"')
w=lambda n,d:f'<path id="ledge-{n}" class="rm-s-wall" data-layer="walls" d="{d}"/>\n'
s=s[:i]+w(75,'M1096,1071 L1101,1071 L1104,1074 L1103,1078 L1101,1079 L1097,1080')+w(76,'M1101,1079 L1102,1083 L1104,1086 L1105,1090 L1109,1092 L1115,1091')+s[i:]
open(P,'w').write(s)
