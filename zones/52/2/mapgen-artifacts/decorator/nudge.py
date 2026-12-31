import re,sys
p='out/decor.svg'; s=open('scratch/decor.before-nudge.svg').read()
new={'thicket-m-1':'M926,926 L940,904 L960,900 L982,922 L976,940 L936,942 Z',
'thicket-m-2':'M974,968 L986,954 L1000,966 L996,980 L980,980 Z',
'thicket-m-17':'M1100,1382 L1116,1352 L1138,1336 L1158,1354 L1158,1372 L1128,1382 Z'}
for k,d in new.items():
    s,n=re.subn(r'(id="%s"[^>]* d=")[^"]*'%k,lambda m:m.group(1)+d,s); assert n==1,k
open(p,'w').write(s)
