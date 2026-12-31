import re
p='out/drawing.svg'; s=open(p).read()
def sub(i,f):
    global s
    m=re.search(r'(<path id="%s"[^>]* d=")([^"]*)(")'%re.escape(i),s); assert m,i
    s=s[:m.start(2)]+f(m.group(2))+s[m.end(2):]
def rep(a,b):
    def f(d):
        assert d.count(a)==1,(a,d.count(a)); return d.replace(a,b)
    return f
for i in ('floor-16','wall-16','wall-17','floor-21','wall-22','wall-23'):
    s,n=re.subn(r'[ \t]*<path id="%s"[^>]*/>\n'%i,'',s); assert n==1,i
# F-6: wall-2 runs on across the mouth to the cliff from the east
sub('wall-2',rep('M762,735 L758,732 L755,734 L753,741 L755,744','M770,736 L764,737 L759,738 L755,741 L755,744'))
sub('wall-tb8434',rep('L770,736 L770,731','L770,736'))
sub('floor-1',rep('L770,736 L770,731 L762,735 L758,732 L755,734 L753,741 L755,744','L770,736 L764,737 L759,738 L755,741 L755,744'))
# K-6: the cliff runs on to the coast line
sub('wall-t040ba.1',lambda d:d+' L1385,815 L1383,809 L1385,806 L1391,807')
sub('wall-t7ff75',rep('L1391,912 L1391,795','L1391,912 L1391,807 L1391,795'))
open(p,'w').write(s)
