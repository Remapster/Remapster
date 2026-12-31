import re
p='out/drawing.svg';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
def rm(i):
    global s
    s,n=re.subn(r'<\w+ id="%s"[^>]*/>\n'%i,'',s); assert n==1,i
def d(i,v):
    global s
    s,n=re.subn(r'(<path id="%s"[^>]* d=")[^"]*'%i,lambda m:m[1]+v,s); assert n==1,i
for g in ['room-%d'%k for k in range(431,437)]+['passage-west','passage-east','passage-south']:
    s,n=re.subn(r'<g id="%s".*?</g>\n'%g,'',s,flags=re.S); assert n==1,g
for i in ['floor-4','wall-te3e02','wall-t5ede4','floor-10','floor-11','wall-t10e87','wall-t9551b','wall-tb12b5']: rm(i)
# embassy porches, closed at the doors
d('wall-t9e786','M962,1165 L946,1179 L946,1189 L962,1203')
d('wall-teaed4','M1092,1123 L1106,1134 L1106,1144 L1092,1156')
d('wall-tfd42d','M1020,1230 L1032,1244 L1042,1244 L1053,1230')
# hall: upper corridor gone, its door shut
r('M1002,707 L1046,707 L1046,806 L1075,806','M1002,798 L1046,798 L1046,806 L1075,806')
d('wall-t8b76d','M1002,798 L1046,798')
d('wall-6','M1002,798 L1002,806'); d('wall-7','M1046,798 L1046,806')
for i in('wall-tbfdbd','wall-tb9f79'): r('id="%s" data-layer="walls-hidden"'%i,'id="%s" data-layer="walls"'%i)
# ring now meets the lower corridor's walls
r('M1002,730 L989,730','M1008,730 L989,730',2); r('L986,749 L1002,749 Z','L986,749 L1008,749 Z')
r('M1002,749 L986','M1008,749 L986')
r('M1046,730 L1059,730','M1040,730 L1059,730',2); r('L1062,749 L1046,749 Z','L1062,749 L1040,749 Z')
r('M1046,749 L1062','M1040,749 L1062')
# side rooms gone, south end, lift recess
r('L973,832 L944,832 L944,845 L902,845 L902,800 L944,800 L944,804 L973,804','L973,832 L947,832 L947,804 L973,804')
r('L1104,804 L1104,790 L1146,790 L1146,842 L1104,842 L1104,832 L1075,832','L1101,804 L1101,832 L1075,832')
r('L1032,1362 L1032,1375 L1016,1375 L1016,1362','L1032,1362 L1032,1365 L1016,1365 L1016,1362')
r('L1206,1269 L1155,1269 L1155,1229','L1206,1269 L1195,1269 L1195,1280 L1168,1280 L1168,1269 L1155,1269 L1155,1229')
d('wall-t20f1b','M1008,1338 L1002,1344 L1002,1356 L1011,1356 L1016,1362 L1016,1365 L1032,1365')
d('wall-15','M1040,1338 L1046,1344 L1046,1356 L1037,1356 L1032,1362 L1032,1365')
d('wall-t2fac1','M1200,1050 L1200,1229 L1206,1229 L1206,1269 L1195,1269 L1195,1280 L1168,1280')
d('wall-t2ec3b','M1142,1206 L1162,1206 L1162,1229 L1155,1229 L1155,1269 L1168,1269 L1168,1280')
open(p,'w').write(s)
