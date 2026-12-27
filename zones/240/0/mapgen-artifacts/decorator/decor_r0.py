import re
p='out/decor.svg'; s=open(p).read()
def setd(i,d):
    global s
    s,n=re.subn(r'(<path id="%s"[^>]* d=")[^"]*'%re.escape(i),lambda m:m.group(1)+d,s); assert n==1,i
setd('consulate.roof','M696,653 L666,681 L690,705 L720,676')
setd('root-w','M1529,428 L1529,458 C1529,472 1558,472 1558,458 L1558,428 C1558,404 1529,404 1529,428 Z')
setd('root-e','M1629,428 L1629,458 C1629,472 1659,472 1659,458 L1659,428 C1659,404 1629,404 1629,428 Z')
s=s.replace('<path id="root-w"','<path id="trunk-w" data-layer="landmarks" class="rm-s-building" d="M1520,446 L1521,432 L1523,418"/>\n<path id="trunk-e" data-layer="landmarks" class="rm-s-building" d="M1671,446 L1674,432 L1678,418"/>\n<path id="root-w"')
open(p,'w').write(s)
