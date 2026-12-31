import re
S={'walkway':('stair.flight',[f'M1000,{y} H1048' for y in (846,852,858,865,871,877,884,890,896)]),
'north-stage':('stair.north',['M947,947 V998 H1101 V947','M953,947 V992 H1095 V947','M960,947 V986 H1088 V947','M966,947 V979 H1082 V947','M973,947 V973 H1075 V947']),
'east-stage':('stair.east',['M1229,1075 H1178 V1229 H1229','M1229,1081 H1184 V1223 H1229','M1229,1088 H1190 V1216 H1229','M1229,1094 H1197 V1210 H1229','M1229,1101 H1203 V1203 H1229']),
'south-stage':('stair.south',['M947,1357 V1306 H1114 V1357','M953,1357 V1312 H1108 V1357','M960,1357 V1318 H1101 V1357','M966,1357 V1325 H1095 V1357','M973,1357 V1331 H1088 V1357']),
'west-stage':('stair.west',['M819,1075 H870 V1229 H819','M819,1081 H864 V1223 H819','M819,1088 H858 V1216 H819','M819,1094 H851 V1210 H819','M819,1101 H845 V1203 H819'])}
# south, west end: only one real tread (947 to 960), so fewer lines there
S['south-stage']=('stair.south',['M947,1357 V1306 H1114 V1357','M947,1312 H1108 V1357','M947,1318 H1101 V1357','M953,1357 V1325 H1095 V1357','M960,1357 V1331 H1088 V1357'])
t=open('out/decor.svg').read()
for g,(i,ls) in S.items():
    b=''.join(f'<path id="{i}-{n+1}" class="rm-s-stair" data-layer="stairs" d="{d}"/>\n' for n,d in enumerate(ls))
    t,n=re.subn(rf'(<g id="{g}"[^>]*>\n).*?(</g>)',lambda m:m[1]+b+m[2],t,flags=re.S); assert n==1
open('out/decor.svg','w').write(t)
