s=open('scratch/draw.py').read()
i=s.index("CX=[(");j=s.index("# south tunnels")
s=s[:i]+"""CX=[(WW,N,'1079,1306 1110,1306 1110,1317 1080,1317',None),
(ST,N,'1115,1206 1115,1227 1108,1234 1105,1241 1104,1251 1105,1260 1108,1265 1114,1269 1123,1270 1131,1270 1135,1264 1139,1255 1139,1243 1137,1237 1128,1232 1127,1222 1127,1206',None),
(H,N,'1091,800 1070,800 1070,813 1091,814',None),
(H,N,'1149,800 1170,800 1170,813 1149,814',None)]
# cave past the west exit, whole
w(WW,N,'1020,1306 1035,1307 1043,1300 1049,1297 1057,1296 1069,1296 1074,1301 1079,1306')
w(WW,N,'1020,1318 1028,1318 1040,1320 1042,1325 1049,1330 1054,1331 1069,1329 1075,1322 1080,1317')
seam('1079,1306 1080,1317')
# round cave past the north passage (map 143/2), from the game map
w(H,N,'1114,829 1106,823 1091,814')
w(H,N,'1091,800 1093,785 1097,776 1107,766 1120,762 1133,766 1142,776 1147,786 1149,800')
w(H,N,'1149,814 1134,820 1126,829')
w(H,N,'1107,782 1120,778 1132,782 1136,790 1135,800 1128,807 1111,807 1103,799 1103,789',close=True)
seam('1091,800 1091,814');seam('1149,800 1149,814')
"""+s[j:]
s=s.replace("    if r<.5:","    ring=f.bounds[3]<=829 and f.bounds[0]==1091 and f.bounds[2]==1149\n    cave=f.bounds[0]==1020 and f.bounds[1]>1290\n    if r<.5 and not(ring or cave):")
s=s.replace("    built= a in","    a=H if ring else WW if cave else a\n    built= not ring and a in")
# new floors last, so ids of r0 stay
s=s.replace("for f in faces:\n","faces.sort(key=lambda f:(f.bounds[0]==1020 and f.bounds[1]>1290)or(f.bounds[3]<=829 and f.bounds[0]==1091))\nfor f in faces:\n",1)
open('scratch/draw.py','w').write(s)
