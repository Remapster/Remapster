import re
p='out/drawing.svg'; s=open(p).read()
n=max(int(x) for x in re.findall(r'id="wall-(\d+)"',s))
def sub(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
W='<path id="wall-%d" class="%s" data-layer="walls"%s d="%s"/>\n'
sub('L825,1394 L825,1413 L818,1426 L807,1432 L800,1432 L798,1438 L800,1444 L811,1444"/>\n',
 'L825,1394 L825,1401"/>\n'
 +W%(n+1,'rm-s-wall','','M825,1401 L831,1402 L838,1405')
 +W%(n+2,'rm-s-wall',' data-unreached="1"','M825,1401 L825,1413 L818,1426 L807,1432 L800,1432 L798,1438 L800,1444 L811,1444 L828,1436 L837,1417 L838,1405'))
sub('d="M811,1444 L828,1436 L837,1417 L838,1398','d="M838,1405 L838,1398')
sub('L813,1382 L825,1394 L825,1413','L813,1382 L825,1394 L825,1401 L825,1413')
sub('L828,1436 L837,1417 L838,1398','L828,1436 L837,1417 L838,1405 L838,1398')
i=s.index('<path id="wall-82"'); j=s.index('\n',i)+1
s=s[:j]+W%(n+3,'rm-s-wall_built','','M944,1132 L953,1132')+s[j:]
open(p,'w').write(s); print(n+1,n+2,n+3)
