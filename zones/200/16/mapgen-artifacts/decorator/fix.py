import re
p='out/decor.svg'; s=open(p).read()
s=re.sub(r'<g id="(flight-\d)">',r'<g id="\1" data-layer="stairs">',s)
s=re.sub(r'(id="water-edge[^"]*" data-layer=)"water"',r'\1"landmarks"',s)
F={'west':"M882,919 L886,916 L890,919 L892,927 L890,935 L886,939 L884,941 L881,932 L880,925 Z",
'middle':"M970,942 L966,936 L964,929 L965,921 L969,917 L973,918 L975,924 L976,931 Z",
'east':"M1164,1005 L1161,1003 L1158,999 L1156,991 L1158,984 L1162,981 L1166,983 L1168,989 L1167,996 Z"}
for k,d in F.items(): s=re.sub(r'(id="water\.pool-%s"[^>]* d=")[^"]*'%k,lambda m:m[1]+d,s)
open(p,'w').write(s)
