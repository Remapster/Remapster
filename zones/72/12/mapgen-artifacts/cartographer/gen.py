import re
# North-west side; the south-east one is the same turned: (u,v) -> (1248-(v-800), 1152+(u-896))
floor="M864,692 L908,692 L908,835 L957,835 L957,892 L949,892 L949,917 L959,927 A89,89 0 0 1 833,927 L843,917 L843,892 L835,892 L835,835 L884,835 L884,716 L864,716 Z"
B='class="rm-s-wall_built" data-layer="walls"'
nw=[("floor-101","class=\"rm-f-floor_built\" data-layer=\"floor-L0\"",floor),
("floor-102","class=\"rm-f-floor_built\" data-layer=\"context\" data-covered=\"no\"","M864,692 L832,692 L832,716 L864,716 Z"),
("wall-t114d2",B,"M864,692 L908,692 L908,800"),
("wall-t9fa99",B,"M908,800 L908,835 L957,835 L957,892 L949,892 L949,917 L959,927"),
("wall-tf6eab",B,"M864,716 L884,716 L884,800"),
("wall-td132f",B,"M884,800 L884,835 L835,835 L835,892 L843,892 L843,917 L833,927"),
("wall-101",B,"M959,927 A89,89 0 0 1 833,927"),
("ledge-te06c7",B,"M843,892 L877,892 L877,902 A19,19 0 0 0 915,902 L915,892 L949,892"),
("wall-tac3a0",B,"M868,899 L871,901 L871,904 L868,906 L865,904 L865,901 Z"),
("wall-t8e604",B,"M924,899 L927,901 L927,904 L924,906 L921,904 L921,901 Z"),
]
def door(i,x,y,vert=False):
    if vert: return [(f"wall-{i}",B,f"M{x},{y-12} L{x},{y-5}"),(f"wall-{i+1}",B,f"M{x},{y+12} L{x},{y+5}")]
    return [(f"wall-{i}",B,f"M{x-12},{y} L{x-5},{y}"),(f"wall-{i+1}",B,f"M{x+12},{y} L{x+5},{y}")]
nw+=door(102,864,704,True)+door(104,896,736)+door(106,896,800)
def rot(d): return re.sub(r'([ML])(\d+),(\d+)|(A\S+ \d+ \d \d) (\d+),(\d+)',lambda m:(m[1] or m[4]+' ')+"%d,%d"%(1248-(int(m[3] or m[6])-800),1152+int(m[2] or m[5])-896),d)
ren={"wall-t114d2":"wall-tcae56","wall-t9fa99":"wall-te9fc1","wall-tf6eab":"wall-t75481","wall-td132f":"wall-t9222a","ledge-te06c7":"ledge-taf7a6","wall-tac3a0":"wall-t324ef","wall-t8e604":"wall-t6d52c"}
se=[(ren.get(i) or re.sub(r'-1(\d\d)$',r'-2\1',i),a,rot(d)) for i,a,d in nw]
def g(id,n,x): return f'<g id="{id}" data-name="{n}">\n'+"\n".join(f'<path id="{i}" {a} d="{d}"/>' for i,a,d in x)+"\n</g>\n"
p='out/drawing.svg'; s=open(p).read()
s=s[:s.index('</defs>')+7]+"\n"+g("north-west-hall","North-west hall",nw)+g("south-east-hall","South-east hall",se)+"</svg>\n"
open(p,'w').write(s)
