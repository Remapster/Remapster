W='class="rm-s-wall_built" data-layer="walls"'
F='class="rm-f-floor_built" data-layer="floor-L0"'
out=[]
def g(i,n,*els): out.append(f'<g id="{i}" data-name="{n}">\n'+'\n'.join(els)+'\n</g>')
def p(i,a,d): return f'<path id="{i}" {a} d="{d}"/>'
# round room: ring from the south door jamb clockwise to the north one, with its five piers
ring="M780,1037 L777,1044 L768,1054 L767,1054 L758,1053 L755,1057 L755,1061 L742,1064 L729,1061 L729,1057 L726,1053 L717,1054 L708,1044 L703,1031 L707,1029 L709,1024 L707,1019 L703,1017 L708,1004 L717,994 L726,995 L729,991 L729,987 L742,984 L755,987 L755,991 L758,995 L767,994 L768,994 L777,1004 L780,1011"
ring=ring.replace("L768,1054 L767,1054","L767,1054").replace("L767,994 L768,994","L767,994")
shrine="M743,1005 L751,1007 L758,1013 L760,1024 L758,1035 L751,1041 L743,1043 L743,1034 L735,1031 L732,1024 L735,1017 L743,1014 Z"
g('round-room','Round Room',
  p('floor-round-room',F+' fill-rule="evenodd"',ring+' Z '+shrine),
  p('wall-td65d9',W,'M792,1037 L'+ring[1:]+' L792,1011'), p('wall-t3e60f',W,shrine))
g('west-corridor','West Corridor',
  p('floor-west-corridor',F,"M780,1011 L968,1011 L968,1037 L780,1037 Z"),
  p('wall-west-corridor-n',W,"M792,1011 L956,1011"),
  p('wall-west-corridor-s',W,"M792,1037 L956,1037"))
n="M968,1011 L974,995 L983,983 L995,974 L1009,968 L1024,966 L1039,968 L1053,974 L1065,983 L1074,995 L1080,1011"
s="L1080,1037 L1074,1053 L1065,1065 L1053,1074 L1039,1080 L1024,1082 L1009,1080 L995,1074 L983,1065 L974,1053 L968,1037"
g('lift-hall','Lift Hall',
  p('floor-lift-hall',F,n+' '+s+' Z'),
  p('wall-lift-hall-n',W,'M956,1011 L'+n[1:]+' L1092,1011'), p('wall-lift-hall-s',W,'M1092,1037 '+s+' L956,1037'))
g('east-corridor','East Corridor',
  p('floor-east-corridor',F,"M1139,928 L1165,928 L1165,1139 L1139,1139 L1139,1037 L1080,1037 L1080,1011 L1139,1011 Z"),
  p('wall-t333b5',W,"M1092,1011 L1139,1011 L1139,940"),
  p('wall-t03a0a',W,"M1092,1037 L1139,1037 L1139,1127"),
  p('wall-east-corridor-e',W,"M1165,940 L1165,1127"))
g('north-room','North Room',
  p('floor-north-room',F,"M1120,864 L1184,864 L1184,928 L1120,928 Z"),
  p('floor-platform','class="rm-f-floor_built" data-layer="floor-L1"',"M1138,876 L1166,876 L1166,903 L1138,903 Z"),
  p('wall-north-room',W,"M1139,940 L1139,928 L1120,928 L1120,864 L1184,864 L1184,928 L1165,928 L1165,940"),
  p('ledge-t77c80',W,"M1146,915 L1146,903 L1138,903 L1138,876 L1166,876 L1166,903 L1158,903 L1158,915"))
rub="L1051,1143 L1047,1147 L1045,1154 L1042,1158 L1041,1165"
g('south-corridor','South Corridor',
  p('floor-south-corridor',F,"M960,1139 L1165,1139 L1165,1152 L1163,1158 L1158,1163 L1152,1165 L960,1165 Z"),
  p('wall-t34520',W,"M1055,1139 L1139,1139 L1139,1127"),
  p('wall-t6f3e4',W,"M1041,1165 L1152,1165 L1158,1163 L1163,1158 L1165,1152 L1165,1127"),
  p('wall-rubble','class="rm-s-wall" data-layer="walls"',"M1055,1139 "+rub),
  p('wall-beyond-rubble',W+' data-unreached="1"',"M1055,1139 L960,1139 L960,1165 L1041,1165"))
src=open('drawing.svg').read()
open('out/drawing.svg','w').write(src.replace('</svg>','\n'.join(out)+'\n</svg>'))
import re
t=open('out/drawing.svg').read(); c={}
def r(m):
    k=m[1]; 
    if re.match(r't[0-9a-f]{5}$',m[2]): return m[0]
    c[k]=c.get(k,0)+1; return f'<path id="{k}-{c[k]}"'
open('out/drawing.svg','w').write(re.sub(r'<path id="(floor|wall|ledge)-([^"]+)"',r,t))
