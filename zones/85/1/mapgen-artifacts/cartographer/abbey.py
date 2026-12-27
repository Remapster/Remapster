import re
P='out/drawing.svg'; s=open(P).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
E='M1074,1033 L1079,1046 L1073,1056 L1072,1062 L1076,1068 L1070,1068 L1064,1062 L1066,1054 L1072,1047 L1071,1038 Z'
S='M1082,1076 L1086,1085 L1086,1090 L1082,1098 L1072,1104 L1059,1107 L1049,1105 L1037,1097 L1030,1090 L1027,1084 L1032,1085 L1042,1096 L1051,1099 L1062,1099 L1073,1096 L1080,1090 Z'
W='M1017,1062 L1014,1053 L1015,1046 L1021,1037 L1027,1036 L1030,1027 L1030,1022 L1040,1014 L1049,1014 L1062,1017 L1067,1021 L1069,1027 L1066,1030 L1062,1023 L1056,1020 L1048,1019 L1042,1022 L1039,1028 L1034,1027 L1031,1036 L1026,1040 L1021,1045 L1020,1055 Z'
m=re.search(r'<path id="wall-t91eb8"[^>]*>',s)
w=lambda i,d,x='':f'<path id="{i}" class="rm-s-wall" data-layer="walls"{x} d="{d}"/>'
p=' data-pit="1"'
s=s.replace(m[0],'\n'.join([w('wall-t91eb8','M1076,1068 L1079,1067 L1082,1076'),w('wall-t91eb8.1','M1027,1084 L1014,1084 L1009,1078 L1012,1069 L1017,1062'),w('wall-70',W,p),w('wall-71',E,p),w('wall-72',S,p)]))
m=re.search(r'<path id="floor-1" [^>]*>',s)
print([x[:60] for x in re.search(r' d="([^"]+)"',m[0])[1].split('M')])
s=s.replace(m[0],m[0].replace('"/>',f' {W} {E} {S}"/>'))
# gates: posts end where the door's opening starts, the square ends counted
rep('M776,1108 L776,1116','M776,1108 L776,1114'); rep('M776,1124 L776,1132','M776,1126 L776,1132')
rep('M1298,860 L1291,860','M1297,860 L1291,860'); rep('M1315,860 L1307,860','M1315,860 L1308,860')
i=s.index('<path id="wall-44"')
s=s[:i]+'<path id="wall-73" class="rm-s-wall_built" data-layer="walls" d="M538,1088 L540,1088"/>\n<path id="wall-74" class="rm-s-wall_built" data-layer="walls" d="M551,1088 L547,1088"/>\n'+s[i:]
open(P,'w').write(s)
