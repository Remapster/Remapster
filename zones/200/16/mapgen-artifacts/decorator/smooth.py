import re
p='out/decor.svg'; s=open(p).read()
C={'west':("M882,919 C888,914 892,920 892,927 C892,934 888,939 884,941"," L881,932 L880,925 Z"),
'middle':("M970,942 C966,938 964,934 964,928 C964,920 968,915 973,918"," L975,924 L976,931 Z"),
'east':("M1164,1005 C1159,1002 1156,997 1156,991 C1156,984 1161,979 1166,983"," L1168,989 L1167,996 Z")}
for k,(e,r) in C.items():
    for i,d in (('water.pool-'+k,e+r),('water-edge.pool-'+k,e)):
        s,n=re.subn(r'(id="%s"[^>]* d=")[^"]*'%re.escape(i),lambda m:m[1]+d,s); assert n==1
open(p,'w').write(s)
