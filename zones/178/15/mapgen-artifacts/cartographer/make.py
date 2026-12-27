import re
p='out/drawing.svg'; s=open(p).read()
head=s[:s.index('</defs>')+7]
F='class="rm-f-floor_built"'; W='class="rm-s-wall_built"'
def pt(x,y,r): return f'{2048-x},{2176-y}' if r else f'{x},{y}'
def tr(d,r):
    # points are written as (x,y); a half turn keeps arc sweeps
    return re.sub(r'\((\d+),(\d+)\)',lambda m:pt(int(m[1]),int(m[2]),r),d)
A='A55 55 0 '
# west hall, clockwise from the north-west alcove; the east hall is the same after a half turn
east=f'M(743,912) {A}0 1 (821,973) {A}0 1 (830,1070) L(822,1088) L(830,1106) {A}0 1 (821,1203) {A}0 1 (815,1245) L(806,1253) L(818,1267) L(907,1267)'
room=f'{A}1 1 (907,1293)'
south=f'L(814,1293) L(798,1287) L(786,1268) {A}0 1 (743,1264)'
west=f'M(722,1244) {A}0 1 (714,1214) {A}0 1 (686,1171) {A}0 1 (645,1143) {A}1 1 (645,1033) {A}0 1 (686,1005) {A}0 1 (714,962) {A}0 1 (722,932)'
n='L(731,905) L(713,892) L(711,875) L(697,875) L(683,889) L(682,903) L(700,906) L(715,925) L(722,932)'
alcN=f'M(743,912) {n} A14 14 0 0 0 (743,912) Z'
mn=re.sub(r'\((\d+),(\d+)\)',lambda m:f'({m[1]},{2176-int(m[2])})',n)
alcS=f'M(743,1264) {mn} A14 14 0 0 1 (743,1264) Z'
g=[]
P=re.findall(r'\(\d+,\d+\)',n)
back=' '.join('L'+q for q in P[-2::-1])
whole=f"{east} {room} {south} {mn} {west[len('M(722,1244) '):]} {back} Z"
ids=[('wall-t4e60e','wall-t1dac4'),('wall-t79528','wall-t26e36')]
for r,(gid,name,rid,rname) in enumerate([('west-hall','West hall','south-round-room','South round room'),('east-hall','East hall','north-round-room','North round room')]):
    fl=f'{east} L(907,1293) {south} A14 14 0 0 0 (722,1244) {west[len("M(722,1244) "):]} A14 14 0 0 0 (743,912) Z'
    rooms=f'M(907,1267) {room} Z'
    lay='floor-L1' if r else 'floor-L0'
    a,b=ids[r]
    if r: a,b='wall-t79528','wall-t26e36'
    g.append(f'''<g id="{gid}" data-name="{name}">
<path id="floor-{r*2+1}" {F} data-layer="floor-L0" d="{tr(fl,r)}"/>
<path id="{a}" {W} data-layer="walls" d="{tr(whole,r)}"/>
<path id="wall-{r*2+1}" {W} data-layer="walls" d="{tr('M(743,912) A14 14 0 0 1 (722,932)',r)}"/>
<path id="wall-{r*2+2}" {W} data-layer="walls" d="{tr('M(743,1264) A14 14 0 0 0 (722,1244)',r)}"/>
</g>
<g id="{rid}" data-name="{rname}">
<path id="floor-{r*2+2}" {F} data-layer="{lay}" d="{tr(rooms,r)}"/>
</g>''')
o='L946,1040 L946,926 L954,906 L968,892 L986,882'
i='L990,910 L980,915 L975,926 L975,1038 L984,1047'
g.append(f'''<g id="low-way" data-name="Low way">
<path id="floor-5" {F} data-layer="floor-L0" d="M971,1067 L953,1058 {o} L1024,882 L1024,910 {i} A57 57 0 0 1 990,1042 L1013,1072 A19 19 0 0 1 1024,1069 L1024,1031 A57 57 0 1 1 971,1067 Z"/>
<path id="floor-6" {F} data-layer="context" d="M1024,882 L1056,882 L1056,910 L1024,910 Z"/>
<path id="wall-te4075" {W} data-layer="walls" d="M1024,882 L986,882 L968,892 L954,906 L946,926 L946,1040 L953,1058 L971,1067 A57 57 0 1 0 984,1047 L975,1038 L975,926 L980,915 L990,910 L1024,910"/>
</g>
<g id="spiral-room" data-name="Spiral room">
<path id="floor-7" {F} data-layer="floor-L1" d="M1024,1031 A57 57 0 0 1 1081,1088 L1043,1088 A19 19 0 0 0 1024,1069 Z"/>
<path id="floor-8" {F} data-layer="context" data-covered="no" d="M1024,1031 A57 57 0 0 0 990,1042 L1013,1072 A19 19 0 0 1 1024,1069 Z"/>
<path id="ledge-tec311" {W} data-layer="walls" d="M1013,1072 A19 19 0 1 1 1005,1088"/>
</g>''')
open(p,'w').write(head+'\n'+'\n'.join(g)+'\n</svg>\n')
