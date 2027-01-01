import re
p='out/drawing.svg';t=open(p).read()
def sub(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
sub('M749,666 L779,666 L779,678 L749,678Z','M750,666 L779,666 L779,678 L750,678Z') if 'L749,678Z' in t else sub('M749,666 L779,666 L779,678 L748,678Z','M750,666 L779,666 L779,678 L750,678Z')
# water out of the floor: under the three bridges, and the two sunk canal ends
m=re.search(r'(<path id="floor-1" [^>]* d=")([^"]*)"',t)
holes=[(987,787,997,813),(1115,915,1125,941),(1179,1043,1189,1069),(919,731,925,741),(1111,1115,1117,1125)]
t=t.replace(m[0],m[1]+m[2]+''.join(f' M{a},{b} L{c},{b} L{c},{d} L{a},{d}Z' for a,b,c,d in holes)+'"')
# sunk ends: one closed wall line each
sub('L931,741 L919,741 L919,731 L997,731 L997,797"','L931,741 L925,741 M925,731 L997,731 L997,797"')
sub('d="M925,731 L925,741"','d="M919,731 L925,731 L925,741 L919,741Z"')
sub('L1123,1125 L1111,1125 L1111,1115 L1161,1115','L1123,1125 L1117,1125 M1117,1115 L1161,1115')
sub('d="M1117,1115 L1117,1125"','d="M1111,1115 L1117,1115 L1117,1125 L1111,1125Z"')
def add(before,lines):
    sub(before,''.join(f'<path id="{i}" class="rm-s-water_edge" data-layer="walls" data-landing="1" d="{d}"/>\n' for i,d in lines)+before)
add('</g>\n<g id="canal-ring"',[('shore-1','M987,787 L997,787'),('shore-2','M987,813 L997,813')])
add('</g>\n<g id="east-canal"',[('shore-3','M1115,915 L1125,915'),('shore-4','M1115,941 L1125,941')])
add('</g>\n<g id="west-canal"',[('shore-5','M1179,1043 L1189,1043'),('shore-6','M1179,1069 L1189,1069')])
open(p,'w').write(t)
