import re
p='out/drawing.svg'; s=open(p).read()
def pts(i): return re.search(r'<polyline id="%s"[^>]* points="([^"]*)"/>\n'%i,s)
a,b=pts('wall-2'),pts('wall-t2f772')
A,B=a[1].split(),b[1].split()
assert A[0]==B[-1] and A[-1]==B[0]
ring=A+B[1:-1]
d='M'+' L'.join(ring)+' Z'
new='<path id="wall-t2f772" data-layer="walls" class="rm-s-wall" data-pit="1" d="%s"/>\n'%d
s=s.replace(b[0],new).replace(a[0],'')
open(p,'w').write(s)
