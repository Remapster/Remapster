import re,json
p='out/decor.svg';s=open(p).read()
for i,d in (("stone.leaning","M1312,970 C1302,944 1314,921 1332,902 L1349,933 C1343,945 1338,957 1336,970 Z"),
 ("stone.leaning-band","M1319,963 C1313,946 1320,929 1332,914 M1328,963 C1325,950 1330,938 1339,926")):
    s,n=re.subn(r'(<path id="%s" [^>]* d=")[^"]*'%re.escape(i),lambda m:m[1]+d,s);assert n==1
open(p,'w').write(s)
