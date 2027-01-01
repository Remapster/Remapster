import re
p='out/drawing.svg'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
def d(i):
    m=re.search(r'<path id="%s"[^>]*? d="([^"]*)"/>\n?'%i,s); assert m,i; return m
def setd(i,new):
    global s
    m=d(i); s=s[:m.start(1)]+new+s[m.end(1):]
def sub(i,a,b):
    o=d(i).group(1); assert o.count(a)==1,(i,a); setd(i,o.replace(a,b))
W=[(1192,876),(1198,882),(1203,886),(1205,889),(1206,891),(1206,899),(1205,901),(1203,904),(1198,910),(1193,912)]
E=[(1237,872),(1232,879),(1225,884),(1221,888),(1220,889),(1218,895),(1218,902),(1219,904),(1221,907),(1226,911),(1232,915),(1237,920)]
j=lambda q:' L'.join('%d,%d'%t for t in q)
nW,nE,sW,sE=3,3,6,7   # where the covered lines meet the sides
setd('wall-93','M'+j(W)); setd('wall-94','M'+j(E))
setd('wall-90','M'+j([W[nW],E[nE]])); setd('wall-91','M'+j([W[sW],E[sE]]))
setd('floor-20','M'+j(W[nW:sW+1]+E[nE:sE+1][::-1])+' Z')
# north arm: floor-2 starts at 1237,872 and ends on the west side
o=d('floor-2').group(1); print('f2 end',o[-120:])
o=d('floor-4').group(1)
sub('floor-4','L1230,920 L1239,921 L1226,905 L1198,905 L1192,912 L1192,913 Z','L1230,920 L'+j(E[sE:][::-1])+' L'+j(W[sW:])+' Z')
sub('wall-11','L1230,920 L1239,921','L1230,920 L1237,920 L1239,921')
sub('floor-5','L1192,913 L1192,912 L1198,905 L1226,905 L1239,921','L1192,913 L'+j(W[sW:][::-1])+' L'+j(E[sE:])+' L1239,921')
sub('floor-5','L1239,872 L1236,876 L1222,887 L1198,887 L1191,875','L1239,872 L'+j(E[:nE+1])+' L'+j(W[:nW+1][::-1])+' L1191,875')
o=d('floor-2').group(1); k=o.index(' Z'); head,rest=o[:k],o[k:]
t='L1192,876 L1191,875 L1198,887 L1222,887 L1236,876 L1239,872'
assert head.endswith(t) and o.startswith('M1237,872 ')
setd('floor-2',head[:-len(t)]+'L'+j(W[:nW+1])+' L'+j(E[1:nE+1][::-1])+rest)
# three pieces a side with shared ends: reach knows the middle one as the bridge's edge
setd('wall-93','M'+j(W[nW:sW+1])); setd('wall-94','M'+j(E[nE:sE+1]))
setd('ledge-9','M'+j(W[:nW+1])); setd('ledge-10','M'+j(W[sW:]))
setd('ledge-11','M'+j(E[:nE+1])); setd('ledge-12','M'+j(E[sE:]))
open(p,'w').write(s)
