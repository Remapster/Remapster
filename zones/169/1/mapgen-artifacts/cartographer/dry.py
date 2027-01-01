import re,json
p='out/drawing.svg';t=open(p).read()
def sub(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
for a,b,c,d in [(987,787,997,813),(1115,915,1125,941),(1179,1043,1189,1069)]:
    sub(f' M{a},{b} L{a},{d} L{c},{d} L{c},{b}Z','')
for a,b,c,d in [(919,731,925,741),(1111,1115,1117,1125)]:
    sub(f' M{a},{b} L{a},{d} L{c},{d} L{c},{b}Z','')
for i in range(57,63):
    t,n=re.subn(r'<path id="ledge-%d" class="rm-s-water_edge"[^>]*/>\n'%i,'',t); assert n==1
sub('L931,741 L925,741 M925,731 L997,731','L931,741 L919,741 L919,731 L997,731')
sub('d="M919,731 L925,731 L925,741 L919,741Z"','d="M925,731 L925,741"')
sub('L1123,1125 L1117,1125 M1117,1115 L1161,1115','L1123,1125 L1111,1125 L1111,1115 L1161,1115')
sub('d="M1111,1115 L1117,1115 L1117,1125 L1111,1125Z"','d="M1117,1115 L1117,1125"')
open(p,'w').write(t)
