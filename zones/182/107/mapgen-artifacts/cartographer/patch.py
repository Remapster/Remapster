import re,sys
P=lambda s:[tuple(map(int,a.split(','))) for a in s.split()]
D=lambda p:'M'+' L'.join('%d,%d'%q for q in p)+' Z'
t=open('scratch/t0.svg').read()
# inner edge of each rim patch, from the start of its natural rim line to its end
RIM=[('wall-t01085',"893,763 900,766 912,763 925,763 938,760 946,754 948,740 951,730 951,722 948,712"),
('wall-t28458',"1418,1045 1412,1042 1400,1045 1387,1040 1374,1038 1361,1045 1359,1056 1355,1070 1355,1077 1362,1085 1364,1096"),
('wall-t00a59',"1307,1096 1298,1093 1290,1095 1278,1096 1272,1090 1259,1096 1256,1102"),
('wall-t2b7dc',"1079,1231 1082,1223 1079,1210 1079,1194 1075,1180 1060,1175 1042,1173 1028,1176")]
IN=["913,1077 926,1067 937,1065 956,1068 964,1071 970,1083 965,1089 958,1092 952,1102 938,1105 936,1100 926,1102 919,1094 913,1083",
"1078,1109 1100,1109 1105,1115 1105,1122 1100,1136 1092,1137 1084,1131 1080,1125 1073,1121"]
if 'rim' in sys.argv: IN=[]
m=re.search(r'<path id="floor-1".*?d="(.*?)"/>',t); rings=[P(r.replace('M','').replace(' L',' ')) for r in m[1].split(' Z') if r.strip()]
o=rings[0]; new=[]
for w,e in RIM:
    r=P(re.search(r'id="%s".*?d="M(.*?)"'%w,t)[1].replace(' L',' ')); e=P(e)
    dbl=o+o; i=next(k for k in range(len(o)) if dbl[k:k+len(r)]==r)
    dbl=o[i:]+o[:i]; o=[r[0]]+e+dbl[len(r)-1:]
    new.append(r+e[::-1])
new+=[P(s) for s in IN]; rings=[o]+rings[1:]+[P(s) for s in IN]
f=m[0].replace(m[1],' '.join(map(D,rings)))
for i,p in enumerate(new,2): f+='\n<path id="floor-%d" class="rm-f-floor_field" data-layer="floor-L0" d="%s"/>'%(i,D(p))
open('out/drawing.svg','w').write(t.replace(m[0],f))
