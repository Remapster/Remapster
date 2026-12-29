import re
p='out/decor.svg'; s=open(p).read()
def cr(t):
    P=[tuple(map(int,a.split(','))) for a in t.split()]
    o=''
    for i in range(len(P)-1):
        a=P[max(i-1,0)];b=P[i];c=P[i+1];d=P[min(i+2,len(P)-1)]
        o+=' C%d,%d %d,%d %d,%d'%(round(b[0]+(c[0]-a[0])/6),round(b[1]+(c[1]-a[1])/6),round(c[0]-(d[0]-b[0])/6),round(c[1]-(d[1]-b[1])/6),*c)
    return P[0],o
for t in ["1236,991 1243,990 1248,994 1249,1003","1252,1043 1262,1044 1270,1049 1277,1056 1276,1067 1265,1079 1256,1082 1243,1084 1234,1079 1232,1068 1231,1058"]:
    P=t.split(); old='L'+' L'.join(P[1:]); _,new=cr(t)
    assert s.count(old)==2,s.count(old)
    s=s.replace(old,new.strip())
open(p,'w').write(s)
