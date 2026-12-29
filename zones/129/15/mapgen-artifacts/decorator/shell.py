import re
s=open('out/decor.svg').read()
def d(i,v):
    global s
    s,n=re.subn(r'(<path id="%s"[^>]*? d=")[^"]*'%i,lambda m:m[1]+v,s); assert n==1
d('shell','M1149,940 L1148,931 L1154,921 Q1161,919 1163,924 Q1169,925 1168,931 Q1173,934 1170,939 Q1172,945 1166,946 L1157,945 Z')
d('shell-ribs','M1149,940 L1163,924 M1149,940 L1168,931 M1149,940 L1170,939')
open('out/decor.svg','w').write(s)
