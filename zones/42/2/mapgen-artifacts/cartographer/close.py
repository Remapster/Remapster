import re
p='out/drawing.svg'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
for i in (18,19,20,21):
    s,n=re.subn(r'<path id="floor-%d" [^>]*/>\n'%i,'',s); assert n==1
def edit(id,f):
    global s
    m=re.search(r'<path id="%s" [^>]*? d="([^"]*)"'%id,s); d=f(m[1]); assert d!=m[1]
    s=s[:m.start(1)]+d+s[m.end(1):]
def r1(d,a,b):
    assert d.count(a)==1,a; return d.replace(a,b)
NW='L877,621 L866,624 L861,634 L866,645 L877,648'
NE='L1180,634 L1197,637 L1201,647 L1197,658 L1179,661'
SW='L903,780 L885,781 L883,793 L885,803'
SE='L1208,779 L1228,781 L1231,793 L1228,805'
rev=lambda t:' '.join(t.split()[::-1])
def fl(d):
    d=r1(d,'L896,621 Z','L896,621 '+NW+' Z')
    d=r1(d,'L1165,660 L1165,633','L1165,660 '+rev(NE)+' L1165,633')
    d=r1(d,'L917,781 L917,805','L917,781 '+SW+' L917,805')
    return r1(d,'L1195,806 L1195,780','L1195,806 '+rev(SE)+' L1195,780')
edit('floor-1',fl)
edit('wall-tf89b1',lambda d:'M896,649 '+rev(NW)+' L'+d[1:]+' '+NE+' L1165,660')
edit('wall-4',lambda d:'M917,781 '+SW+' L'+d[1:])
edit('wall-1',lambda d:d+' '+SE+' L1195,806')
open(p,'w').write(s)
