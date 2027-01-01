import re
S={
'north':["M960,691 V717 H1088 V691","M953,691 V723 H1095 V691","M947,691 V730 H1101 V691","M940,691 V730","M934,691 V730 H947 V742 H1114 V730 H1101","M947,736 H1114"],
'west':["M819,845 H845 V947 H819","M819,838 H851 V953 H819","M819,832 H858 V960 H819","M864,832 V947","M858,832 H870 V947 H858","M819,825 H845","M819,819 H845 V832","M819,967 H858","M819,973 H858 V960"],
'south':["M973,1101 V1075 H1075 V1101","M966,1101 V1069 H1082 V1101","M960,1101 V1062 H1088 V1101","M960,1056 H1075","M960,1062 V1050 H1075 V1062","M953,1075 V1101","M960,1075 H947 V1101","M1095,1062 V1101","M1088,1062 H1101 V1101"],
'east':["M1229,845 H1203 V947 H1229","M1229,838 H1197 V953 H1229","M1229,832 H1190 V960 H1229","M1184,845 V960","M1190,845 H1178 V960 H1190","M1229,825 H1190","M1229,819 H1190 V832","M1203,967 H1229","M1203,960 V973 H1229"]}
L=[]
for k,ds in S.items():
  for i,d in enumerate(ds,1):L.append(f'<path id="stairs.{k}-{i}" class="rm-s-stair" data-layer="stairs" d="{d}"/>')
C=[('north-w',973,666,919,683),('north-e',1075,666,1131,683),('west-n',794,845,812,787),('west-s',794,947,812,1003),('east-n',1254,845,1236,787),('east-s',1254,947,1236,1003),('south-w',973,1126,917,1108),('south-e',1075,1126,1131,1108)]
for n,x,y,a,b in C:
  L.append(f'<path id="column.{n}.wing" class="rm-s-building" data-layer="landmarks" d="M{x},{y} L{a},{b}"/>')
  L.append(f'<rect id="column.{n}" class="rm-f-paper rm-s-building" data-layer="landmarks" x="{x-8}" y="{y-8}" width="16" height="16"/>')
B=[f'<path id="stairs.bridge-{i}" class="rm-s-stair" data-layer="stairs" d="M1000,{y} H1048"/>' for i,y in enumerate((1152,1158,1165,1171,1178,1184,1190,1197,1203),1)]
p='out/decor.svg';s=open(p).read()
for g,l in(('arena',L),('bridge',B)):
  s=re.sub(rf'(<g id="{g}"[^>]*>\n).*?(</g>)',lambda m:m[1]+'\n'.join(l)+'\n'+m[2],s,flags=re.S)
open(p,'w').write(s)
