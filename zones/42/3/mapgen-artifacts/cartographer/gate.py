import re
p='out/drawing.svg'; s=open(p).read()
a='M1096,824 L1095,851 L1097,871 L1104,877 '
b=' L1124,877 L1130,871 L1132,863 L1132,824 L1128,821 L1114,819 L1101,821 Z'
assert s.count(a)==1 and s.count(b)==1
s=s.replace(a,'M1104,877 ').replace(b,' L1124,877 Z')
for i in ('wall-4','wall-5'):
    s,n=re.subn(r'<path id="%s" [^>]*/>\n'%i,'',s); assert n==1
s,n=re.subn(r'<path id="wall-7" [^>]*/>','<path id="auto" data-layer="walls" class="rm-s-wall_built" d="M1104,877 L1124,877"/>',s); assert n==1
open(p,'w').write(s)
