import re
p='out/decor.svg'; s=open(p).read()
a='L1461,786 C1488,814 1511,847 1527,882"'
assert a in s and 'd="M1557,1038 C1553,1124 1519,1202 1461,1262' in s
s=s.replace(a,'L1461,786 C1522,849 1557,932 1557,1024 Z"')
s=s.replace('d="M1557,1038 C1553,1124 1519,1202 1461,1262','d="M1557,1024 C1557,1116 1522,1199 1461,1262')
s,n=re.subn(r'<path id="tower-outline-east"[^\n]*\n','',s); assert n==1
open(p,'w').write(s)
