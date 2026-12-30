import re
p='out/drawing.svg'; s=open(p).read()
walk='M510,964 L520,956 L536,956 L560,981 L570,981 L583,994 L583,1006 L607,1030 L607,1042 L597,1051'
def setd(i,d):
    global s
    s,n=re.subn(r'(<path id="%s"[^>]* d=")[^"]*'%i,lambda m:m[1]+d,s); assert n==1,i
setd('floor-40',walk+' Z'); setd('ledge-te62f5',walk)
setd('floor-54','M1424,758 L1475,707 L1465,697 L1490,672 L1473,654 L1440,687 L1431,678 L1395,714 L1431,751')
open(p,'w').write(s)
