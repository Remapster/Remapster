import re
p='out/drawing.svg'; s=open(p).read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
def rm(i):
    global s
    s,n=re.subn(r'<path id="%s" [^>]*/>\n'%re.escape(i),'',s); assert n==1,i
# F-10: solid rock where the west sea cave was
for i in('floor-18','floor-19','wall-18','wall-20','floor-22'): rm(i)
sub('L791,1215 L780,1221 L778,1229 L781,1234 L783,1234 L787,1229','L791,1215 L789,1222 L787,1229')
sub('L791,1215 L786,1218"','L791,1215 L789,1222 L787,1229"')
sub('M779,1224 L778,1229 L781,1234 L783,1234','M780,1235 L783,1234')
sub('d="M816,1217 L813,1206','d="M815,1230 L816,1217 L813,1206')
# K-6: the cave ends blind
sub('d="M1378,780 L1378,816"','d="M1378,816 L1378,780 L1387,780"')
# F-6: new rocks beside the tunnel mouth
sub('L779,731 L777,732 L771,728','L779,731 L776,738 L769,736 L770,733 L775,732 L771,728',2)
open(p,'w').write(s)
