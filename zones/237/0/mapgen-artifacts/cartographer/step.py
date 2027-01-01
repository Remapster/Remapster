import re
p='out/drawing.svg'; s=open(p).read()
a='d="M1263,1006 L1270,987 L1287,964 L1305,951 L1325,943 L1342,941"/>\n'
b='d="M1263,1042 L1270,1061 L1287,1084 L1305,1097 L1325,1105 L1342,1107"/>\n'
assert s.count(a)==1 and s.count(b)==1
f='<path id="%s" class="rm-s-wall_built" data-layer="walls" d="%s"/>\n'
s=s.replace(a,a+f%('wall-step-n1','M1342,904 L1342,910')+f%('wall-step-n2','M1342,933 L1342,941'))
s=s.replace(b,b+f%('wall-step-s1','M1342,1107 L1342,1115')+f%('wall-step-s2','M1342,1138 L1342,1144'))
open(p,'w').write(s)
