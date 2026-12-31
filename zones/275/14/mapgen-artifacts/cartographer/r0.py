import re
p='out/drawing.svg'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
for i in ('floor-2','floor-5'):
    s,n=re.subn(r'<path id="%s" [^>]*/>\n'%i,'',s); assert n==1
# floor-7 + walls: one point north, one south
rep('d="M1065,1097 L1167,1097 L1167,1107','d="M1065,1097 L1100,1097 L1116,1110 L1132,1097 L1167,1097 L1167,1107')
rep('L1141,1263 L1065,1263 L1065,1212','L1141,1263 L1132,1263 L1116,1250 L1100,1263 L1065,1263 L1065,1212')
rep('d="M1093,1097 L1167,1097','d="M1093,1097 L1100,1097 L1116,1110 L1132,1097 L1167,1097')
rep('d="M1065,1253 L1065,1263 L1141,1263','d="M1065,1253 L1065,1263 L1100,1263 L1116,1250 L1132,1263 L1141,1263')
rep('</g>\n<g id="north-hall"','<path id="wall-shaft" class="rm-s-wall_built" data-layer="walls" data-pit="1" d="M817,849 L967,849 L967,999 L817,999 Z"/>\n</g>\n<g id="north-hall"')
open(p,'w').write(s)
