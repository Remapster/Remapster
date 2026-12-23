import re
P=lambda s:[tuple(map(int,p.split(','))) for p in re.findall(r'\d+,\d+',s)]
W={m[0]:P(m[1]) for m in re.findall(r'id="(wall-t\w+)".*? d="([^"]*)"',open('walls.svg').read())}
a=W['wall-t0f0d9']; c=W['wall-t0c15a']
# hand changes to the long lines: notch, tunnel tips, mouths of the closed side tunnels, tips of the rock spits
def sub(l,old,new):
    old,new=P(old),P(new); i=l.index(old[0]); assert l[i:i+len(old)]==old,(old,l[i:i+len(old)]); l[i:i+len(old)]=new
sub(a,'1076,731 1078,711 1078,705 1074,705 1080,698','1076,731 1079,711 1080,698')
sub(a,'1087,809 1102,814 1099,806 1095,802','1087,809 1099,813 1101,809 1096,802')
sub(a,'980,709 970,714 964,722','980,709 971,713 964,721')
sub(a,'978,747 996,744 993,750','978,747 1002,744 993,750')
sub(a,'1006,971 998,961 989,962','1006,971 1000,963 990,962')
sub(a,'965,1068 970,1078 978,1084','966,1073 975,1083')
sub(a,'1185,832 1180,833 1176,836 1169,845','1185,832 1174,837 1169,845')
sub(a,'1277,978 1274,974 1263,966','1277,977 1267,968')
sub(a,'1242,1005 1244,1000 1247,1000 1262,1003','1237,1001 1247,1000 1262,1003')
sub(a,'949,758 949,762 953,763 957,761','949,758 949,763 957,761')
# side tunnels at the rock's outer edge, so that the two lines leave floor between them
sub(a,'1262,1003 1268,1006 1284,1018 1288,1019 1292,1018 1291,1013 1288,1007 1276,995','1260,1003 1268,1008 1285,1021 1290,1021 1293,1017 1290,1006 1277,994')
sub(a,'1008,1096 1014,1099 1018,1099 1019,1095 1018,1092 1005,1076','1007,1098 1016,1101 1021,1099 1021,1093 1006,1076')
sub(a,'964,739 952,752 949,758 949,763 957,761 971,750','963,739 950,751 947,760 951,765 957,764 971,751')
sub(a,'1132,822 1128,821 1123,824 1119,831 1117,838 1119,847 1128,860','1133,822 1129,819 1122,821 1117,830 1116,838 1118,848 1128,860')
sub(a,'1199,942 1204,939 1210,937 1224,940 1228,939 1227,935 1223,930 1215,926 1210,925 1201,927','1199,943 1204,940 1210,938 1225,942 1229,938 1227,932 1221,926 1211,923 1201,926')
sub(a,'1096,802 1088,798 1082,797 1073,799','1096,800 1089,796 1082,795 1073,798')
def cutx(l,i0,i1): return l[l.index(i0):l.index(i1)+1]
A=[(1283,1108)]+cutx(a,(1275,1108),(1287,814))+[(1290,815)]
B=[(1290,788)]+cutx(a,(1282,788),(747,853))
C=[(750,874)]+cutx(a,(774,878),(1000,1054))+[(1003,1042)]+cutx(c,(1006,1053),(1276,1133))+[(1283,1133)]
def simp(l,t=1.0):
    if len(l)<3: return l
    (x,y),(u,v)=l[0],l[-1]; n=((u-x)**2+(v-y)**2)**.5 or 1e-9
    d=[abs((u-x)*(y-q)-(x-p)*(v-y))/n if n>1e-6 else ((p-x)**2+(q-y)**2)**.5 for p,q in l[1:-1]]
    m=max(d); i=d.index(m)+1
    return [l[0],l[-1]] if m<t else simp(l[:i+1],t)[:-1]+simp(l[i:],t)
A,B,C=map(simp,(A,B,C))
D=lambda l,z='':'M'+' L'.join(f'{x},{y}' for x,y in l)+z
out=[]
def add(area,id,layer,cls,d,x=''): out.append((area,f'<path id="{id}" class="{cls}" data-layer="{layer}" d="{d}"{x}/>'))
F='rm-f-floor_field'; S='rm-s-wall'
pil=[W['wall-t7fcc5'],W['wall-t7b0e0']]
add('grotto','floor-main','floor-L0',F,D(A+B+C,' Z')+''.join(' '+D(p,' Z') for p in pil),' fill-rule="evenodd"')
T={'north':'971,713 966,703 968,697 978,691 979,687 971,681 959,690 955,702 957,712 964,721',
'centre-west':'1000,963 1001,958 1005,953 1013,951 1021,949 1019,940 1008,940 998,943 991,951 990,962',
'south-west':'966,1073 960,1081 953,1079 946,1070 938,1072 937,1077 946,1088 959,1093 971,1090 975,1083',
'centre':'1185,832 1185,825 1180,817 1169,812 1158,812 1155,817 1158,823 1168,823 1174,828 1174,837',
'east':'1267,968 1274,962 1273,954 1261,942 1264,938 1269,937 1280,946 1284,958 1282,969 1277,977'}
for k,v in T.items(): add('side-tunnels','floor-tunnel-'+k,'floor-L0',F,D(P(v),' Z'))
add('exit-fort-ghelsba','context-west','context',F,D([(747,853)]+P('735,851 712,843 712,864 720,867')+[(750,874)],' Z'))
add('exit-horlais-peak-north','context-north-east','context',F,D(P('1290,788 1297,789 1304,791 1312,798 1316,797 1329,789 1344,788 1344,813 1341,813 1321,821 1313,823 1304,821 1290,815'),' Z'))
add('exit-horlais-peak-south','context-south-east','context',F,D(P('1283,1108 1290,1110 1299,1118 1308,1118 1317,1121 1323,1131 1325,1168 1298,1168 1299,1151 1297,1143 1292,1136 1283,1133'),' Z'))
add('grotto','wall-t0f0d9','walls',S,D(A)); add('grotto','wall-t0f0d9-b','walls',S,D(B)); add('grotto','wall-t0c15a','walls',S,D(C))
for i in('wall-t7fcc5','wall-t7b0e0'): add('grotto',i,'walls',S,D(W[i],' Z'))
for i in('wall-t10658','wall-t7fd9f'): add('grotto',i.replace('wall','ledge'),'walls',S,D(W[i],' Z'))
add('grotto','ledge-rock-south','walls',S,D(P('1038,997 1044,996 1050,1000 1048,1007 1041,1008 1037,1003'),' Z'))
add('grotto','ledge-rock-east','walls',S,D(P('1232,1039 1240,1037 1246,1042 1243,1049 1237,1050 1231,1045'),' Z'))
for k,v in T.items(): add('side-tunnels','wall-tunnel-'+k,'walls',S,D(P(v)))
s=open('drawing.svg').read(); g=''
for ar,n in (('grotto','Yughott Grotto'),('side-tunnels','Side tunnels'),('exit-fort-ghelsba','Way to Fort Ghelsba'),('exit-horlais-peak-north','North way to Horlais Peak'),('exit-horlais-peak-south','South way to Horlais Peak')):
    g+=f'<g id="{ar}" data-name="{n}">\n'+'\n'.join(e for r,e in out if r==ar)+'\n</g>\n'
open('out/drawing.svg','w').write(s.replace('</svg>',g+'</svg>'))
t=open('out/drawing.svg').read()
n={'floor-main':'floor-1','wall-t0f0d9-b':'wall-t0f0d9.1','ledge-rock-south':'ledge-1','ledge-rock-east':'ledge-2','context-west':'floor-7','context-north-east':'floor-8','context-south-east':'floor-9'}
for i,k in enumerate(T): n['floor-tunnel-'+k]=f'floor-{i+2}'; n['wall-tunnel-'+k]=f'wall-{i+1}'
for o,v in n.items(): t=t.replace(f'id="{o}"',f'id="{v}"')
open('out/drawing.svg','w').write(t)
