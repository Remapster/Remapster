import re
p='out/drawing.svg'; t=open(p).read()
assert 'floor-20"' not in t
m=re.search(r'(id="floor-1" .*? d=")([^"]*)(")',t); d=m.group(2)
S=[s.strip() for s in d.split('Z') if s.strip()]
pts=[re.findall(r'[-\d.]+,[-\d.]+',s) for s in S]
a,h=pts[0],pts[3]
i,j=a.index('1609,726'),a.index('1551,598')
new=a[:i+1]+'1604,724 1598,719 1592,711 1593,700 1590,686'.split()+h[15:]+h[:8]+['1568,616','1568,599']+a[j:]
f=lambda P:'M'+' L'.join(P)+' Z'
S[0]=f(new); del S[3]
t=t[:m.start(2)]+' '.join(s if s.endswith('Z') else s+' Z' for s in S)+t[m.end(2):]
def sub(a,b):
    global t
    assert t.count(a)==1,a; t=t.replace(a,b)
sub('L1622,727 L1609,726 L1607,724 L1609,715 L1609,698 L1607,688 L1615,670 L1608,654 L1609,639 L1607,634 L1601,624 L1596,614 L1590,608 L1574,600 L1551,598 L1547,593 L1538,589"/>','L1622,727 L1609,726"/>')
sub('d="M1538,589 L1519,596 L1515,600"','d="M1568,599 L1551,598 L1547,593 L1538,589 L1519,596 L1515,600"')
sub('L1555,617 L1571,616 L1577,617 L1585,623"','L1555,617 L1568,616"')
sub('d="M1585,623 L1591,630 L1591,636 L1594,675 L1590,686 L1587,686 L1584,682 L1576,679"','d="M1576,679 L1584,682 L1587,686 L1590,686 L1593,700 L1592,711 L1598,719 L1604,724 L1609,726"')
t,n=re.subn(r'<path id="ledge-31"[^>]*/>\n','',t); assert n==1
c='<path id="floor-20" class="rm-f-floor_field" data-layer="context" fill-rule="evenodd" d="M1568,599 L1574,600 L1590,608 L1596,614 L1601,624 L1591,630 L1585,623 L1577,617 L1571,616 L1568,616 Z"/>\n'
k=t.index('<path id="floor-10"'); t=t[:k]+c+t[k:]
open(p,'w').write(t)
