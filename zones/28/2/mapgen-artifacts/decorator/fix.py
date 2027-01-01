import re,json
N={
"rubble-n-1":"M1271,806 L1277,805 L1279,815 L1271,815 Z",
"rubble-n-2":"M1284,811 L1290,810 L1289,815 L1283,815 Z",
"rubble-nc-3":"M1277,708 L1283,709 L1281,713 L1277,712 Z",
"rubble-sc-1":"M1270,1335 L1275,1334 L1278,1343 L1271,1346 Z",
"rubble-sc-2":"M1286,1337 L1289,1334 L1289,1345 L1285,1344 Z",
"rubble-sc-3":"M1270,1351 L1277,1349 L1281,1353 L1278,1355 L1271,1355 Z",
}
p="out/decor.svg"; s=open(p).read()
for i,d in N.items():
    s,n=re.subn(r'(id="%s"[^>]* d=")[^"]*'%i, lambda m:m[1]+d, s); assert n==1,i
open(p,"w").write(s)
