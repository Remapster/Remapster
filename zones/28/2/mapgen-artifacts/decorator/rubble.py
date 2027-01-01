import re
N={
"rubble-n-1":"M1271,806 L1278,805 L1280,815 L1271,815 Z",
"rubble-n-2":"M1283,811 L1290,810 L1289,815 L1282,815 Z",
"rubble-n-3":"M1283,803 L1288,803 L1288,806 L1284,807 Z",
"rubble-nc-1":"M1271,696 L1278,694 L1280,701 L1273,704 Z",
"rubble-nc-2":"M1283,696 L1288,694 L1288,703 L1284,705 Z",
"rubble-sw-1":"M1143,1331 L1150,1329 L1151,1339 L1144,1340 Z",
"rubble-sw-2":"M1154,1333 L1160,1330 L1161,1337 L1155,1339 Z",
"rubble-sw-3":"M1150,1343 L1158,1343 L1157,1347 L1151,1347 Z",
"rubble-sc-2":"M1286,1338 L1289,1335 L1289,1347 L1285,1346 Z",
"rubble-sc-4":"M1285,1350 L1289,1349 L1289,1354 L1286,1354 Z",
}
p="out/decor.svg"; s=open(p).read()
for i,d in N.items():
    s,n=re.subn(r'(id="%s"[^>]* d=")[^"]*'%i, lambda m:m[1]+d, s); assert n==1,i
open(p,"w").write(s)
