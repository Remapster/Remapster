import re
p='out/drawing.svg'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
def d(i,new,layer=None):
    global s
    m=re.search(r'<path id="%s"[^>]*/>'%i,s); assert m,i
    t=re.sub(r' d="[^"]*"',' d="%s"'%new,m[0])
    if layer: t=re.sub(r'data-layer="[^"]*"','data-layer="%s"'%layer,t)
    s=s.replace(m[0],t)
def rm(i):
    global s
    s,n=re.subn(r'<path id="%s"[^>]*/>\n'%i,'',s); assert n==1,i
# embassy rooms and back passages are gone
for g in ['room-%d'%k for k in range(431,437)]+['passage-west','passage-east','passage-south']:
    s,n=re.subn(r'<g id="%s".*?</g>\n'%g,'',s,flags=re.S); assert n==1,g
# their doors are shut
d('wall-t9e786','M962,1165 L946,1179 L946,1189')
d('wall-teaed4','M1092,1123 L1106,1134 L1106,1144')
d('wall-tfd42d','M1020,1230 L1032,1244 L1042,1244')
# reception room over the north corridor is gone
rep('d="M1002,707 L1046,707 L1046,806 L1075,806','d="M998,798 L1050,798 L1050,806 L1075,806')
rep('L973,806 L1002,806 Z','L973,806 L998,806 Z')
rm('wall-te3e02')
d('wall-tbfdbd','M1008,707 L1008,781 L1002,781','walls')
d('wall-tb9f79','M1040,707 L1040,781 L1046,781','walls')
d('wall-6','M998,798 L998,806'); d('wall-7','M1050,798 L1050,806')
d('wall-t8b76d','M1024,798 L998,798'); d('wall-t5ede4','M1024,798 L1050,798')
d('wall-t4b9cd','M973,806 L998,806'); d('wall-t3147d','M1050,806 L1075,806')
# the ring now meets the corridor
s=s.replace('M1002,730 L989','M1008,730 L989').replace('M1002,749 L986','M1008,749 L986').replace('L986,749 L1002,749 Z','L986,749 L1008,749 Z')
s=s.replace('M1046,730 L1059','M1040,730 L1059').replace('M1046,749 L1062','M1040,749 L1062').replace('L1062,749 L1046,749 Z','L1062,749 L1040,749 Z')
# rooms beside the hall are gone
rep(' L973,832 L944,832 L944,845 L902,845 L902,800 L944,800 L944,804 L973,804',' L973,832 L947,832 L947,804 L973,804')
rep(' L1075,804 L1104,804 L1104,790 L1146,790 L1146,842 L1104,842 L1104,832 L1075,832',' L1075,804 L1101,804 L1101,832 L1075,832')
# gone exits
rep('L1032,1362 L1032,1375 L1016,1375 L1016,1362','L1032,1362 L1016,1362')
rm('floor-11'); d('wall-t20f1b','M1008,1338 L1002,1344 L1002,1356 L1011,1356 L1016,1362 L1032,1362')
d('wall-15','M1040,1338 L1046,1344 L1046,1356 L1037,1356 L1032,1362')
rep('L1206,1269 L1155,1269 L1155,1229','L1206,1269 L1195,1269 L1195,1280 L1168,1280 L1168,1269 L1155,1269 L1155,1229')
rm('floor-10')
d('wall-t2fac1','M1200,1050 L1200,1229 L1206,1229 L1206,1269 L1195,1269 L1195,1280 L1168,1280')
d('wall-t2ec3b','M1142,1206 L1162,1206 L1162,1229 L1155,1229 L1155,1269 L1168,1269 L1168,1280')
open(p,'w').write(s)
