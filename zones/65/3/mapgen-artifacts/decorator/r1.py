import re
p='out/decor.svg'; s=open(p).read()
s=re.sub(r'<path id="(house-|water\.stream)[^>]*/>\n?','',s)
s=s.replace('x="1303" y="1106"','x="1303" y="1099"').replace('rotate(90 1347 1127)','rotate(90 1347 1120)')
def add(g,x):
    global s
    s=re.sub(r'(<g id="%s"[^>]*>)'%g,lambda m:m.group(1)+'\n'+x,s)
W='<path id="water.stream-%s" data-layer="water" class="rm-f-water rm-s-water_edge" d="%s"/>'
H='<path id="house-%s" data-layer="landmarks" class="rm-f-paper rm-s-building" d="%s"/>\n<circle id="house-dome-%s" data-layer="landmarks" class="rm-s-building" cx="%d" cy="%d" r="5"/>'
add('west-court',W%('west','M773,1049 L777,1053 L787,1053 L794,1047 L794,1037 L784,1027 L787,1012 L792,1002 L807,997 L813,988 L824,974 L837,967 L842,952 L861,944 L877,948 L886,952 L891,967 L896,973 L911,980 L916,980 L916,977 L904,966 L902,954 L897,948 L874,940 L866,931 L855,931 L842,936 L833,945 L827,954 L825,964 L816,970 L813,980 L804,986 L793,987 L784,994 L776,1002 L771,1018 L772,1036 Z'))
add('east-court',W%('east','M1111,996 L1124,999 L1130,1008 L1139,1011 L1146,1021 L1144,1030 L1131,1032 L1130,1040 L1125,1046 L1125,1066 L1130,1072 L1130,1079 L1144,1083 L1147,1095 L1152,1101 L1172,1108 L1170,1101 L1160,1094 L1156,1079 L1144,1077 L1131,1062 L1131,1053 L1139,1040 L1152,1034 L1158,1028 L1157,1018 L1147,1010 L1134,1001 L1127,987 L1114,985 L1105,973 L1100,973 Z'))
add('west-court',H%('north','M876,905 A20,20 0 0 0 916,905 Z','north',896,914))
add('west-court',H%('south','M876,1015 A20,20 0 0 1 916,1015 Z','south',896,1006))
add('east-court',H%('west','M1065,972 A20,20 0 0 1 1065,1012 Z','west',1074,992))
add('east-court',H%('east','M1132,1143 A20,20 0 0 1 1172,1143 Z','east',1152,1134))
add('east-court','<path id="rock-hilltop" data-layer="landmarks" class="rm-f-rock rm-s-building" d="M1142,1060 L1143,1052 L1148,1047 L1161,1046 L1164,1050 L1159,1059 L1158,1066 L1152,1069 L1146,1066 Z"/>\n<path id="rock-crease-hilltop" data-layer="landmarks" class="rm-s-decoration" d="M1149,1051 L1151,1056 L1148,1061 M1158,1050 L1155,1055 L1155,1062"/>')
open(p,'w').write(s)
