import re
W={
"wall-tf0bbf":"1047,960 1042,983 1042,993 1039,1003 1038,1024 1041,1030 1040,1036 1032,1037 1018,1038 1012,1044 1001,1046 1005,1052 1007,1057 1005,1062 1009,1070 1018,1074 1034,1074 1038,1077 1039,1094 1041,1107 1037,1127 1038,1160",
"wall-t99f63":"1038,1160 1036,1173 1024,1175",
"wall-tf8d17":"1024,1193 1028,1193 1037,1188 1052,1174 1064,1171 1074,1158 1073,1138 1079,1130 1088,1129",
"wall-t77f8a":"1088,1111 1078,1111 1072,1104 1074,1090 1074,1017 1084,1011 1095,1009 1108,1000 1113,986 1128,966 1129,952 1132,946 1139,939 1152,937",
"wall-tce11d":"1152,920 1145,921 1129,929 1122,935 1113,948 1111,957 1111,968 1108,973 1094,975 1068,974 1066,970 1065,960"}
C={
"passage-north":"1047,960 1046,949 1036,940 1030,932 1042,922 1054,937 1062,947 1065,960",
"passage-north-east":"1152,920 1165,919 1186,918 1186,946 1170,942 1152,937",
"passage-east":"1088,1111 1102,1111 1116,1115 1122,1115 1122,1135 1118,1135 1103,1128 1088,1129",
"passage-south-west":"1024,1193 1018,1195 1010,1211 1006,1214 994,1196 1002,1187 1012,1181 1024,1175"}
d=lambda s:"M"+" L".join(s.split())
pts=[]
for s in W.values():
    for p in s.split():
        if not pts or pts[-1]!=p: pts.append(p)
o=['<g id="everbloom-hollow" data-name="Everbloom Hollow">']
for n,(i,s) in enumerate(C.items(),2): o.append(f'<path id="floor-{n}" class="rm-f-floor_field" data-layer="context" d="{d(s)} Z"/>')
o.append(f'<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" d="{d(" ".join(pts))} Z"/>')
for i,s in W.items(): o.append(f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="{d(s)}"/>')
o.append('</g>')
t=open('out/drawing.svg').read()
t=re.sub(r'<g id="everbloom-hollow".*?</g>\n','',t,flags=re.S)
open('out/drawing.svg','w').write(t.replace('</svg>',"\n".join(o)+"\n</svg>"))
