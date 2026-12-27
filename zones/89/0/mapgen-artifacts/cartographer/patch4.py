s=open('scratch/build.py').read()
s=s.replace(">=20]\nponds",">=40]\nponds")
s=s.replace("print({g:len(v)","print({g:len(v)",1)
s=s.replace("names={'fields'","""cs=[c for s_,c,_ in final if s_=='-F'];pts=[p for c in cs for p in c if 1240<p[0]<1262 and 1070<p[1]<1105]
nn=min(pts,key=lambda p:(p[0]-1252)**2+(p[1]-1080)**2);ss=min(pts,key=lambda p:(p[0]-1252)**2+(p[1]-1095)**2);print('lake from',nn,ss,sorted(set(pts)))
def co(st,t): return [st]+[tuple(map(int,p.split(','))) for p in t.split()]
emit(co(nn,'1285,1079 1320,1066 1365,1062 1400,1053 1445,1039 1494,1048 1522,1034 1552,1006 1590,1000 1625,982 1662,962 1690,935 1706,910 1728,895 1765,876 1812,869 1838,869 1866,846'),'rm-s-wall',ar='guntower-field',idd='wall-950')
emit(co(ss,'1276,1096 1298,1103 1362,1106 1392,1112 1480,1119 1515,1132 1538,1150 1558,1158 1576,1184 1598,1206 1612,1204 1640,1218 1680,1250 1715,1245 1800,1249 1872,1257'),'rm-s-wall',ar='guntower-field',idd='wall-951')
names={'fields'""",1)
open('scratch/build.py','w').write(s)
