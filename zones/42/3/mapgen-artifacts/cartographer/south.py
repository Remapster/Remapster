import re
p='out/drawing.svg'; s=open(p).read()
def sub(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
sub('L1012,1088 L1013,1109 L1010,1140 L1010,1171 L1012,1181 L1018,1188 L1035,1193 L1036,1217 L1039,1233 L1037,1241 L1020,1244 L1013,1250 L1010,1259 L1010,1280 L1038,1280 L1038,1269 L1057,1260 L1062,1250 L1065,1232 L1063,1185 L1061,1175 L1054,1167 L1040,1165 L1037,1157 L1039,1116 L1036,1087 ','L1012,1088 L1012,1099 L1037,1099 L1036,1087 ')
def d(i,v):
    global s
    s,n=re.subn(r'(<path id="%s" [^>]*? d=")[^"]*"'%i,lambda m:m[1]+v+'"',s); assert n==1
d('wall-6','M1012,1088 L1012,1099')
d('wall-t61a68','M1036,1087 L1037,1099')
s,n=re.subn(r'<path id="wall-8" [^>]*/>','<path id="wall-10" data-layer="walls" class="rm-s-wall" d="M1012,1099 L1037,1099"/>',s); assert n==1
open(p,'w').write(s)
