import re
p='out/drawing.svg'; s=open(p).read()
def d_of(i): return re.search(r'<path id="%s"[^>]* d="([^"]*)"/>'%i,s)[1]
def put(i,d):
    global s
    o=d_of(i); assert s.count('"%s"'%o)==1; s=s.replace('"%s"'%o,'"%s"'%d)
def between(d,a,b,mid):
    "replace what lies between point a and point b (both kept) by mid"
    assert d.count(a)==1 and d.count(b)==1,(a,b)
    i=d.index(a)+len(a); j=d.index(b); assert i<=j
    return d[:i]+' '+(mid+' ' if mid else '')+'L'+b+d[j+len(b):]
# L-6
put('floor-1',between(d_of('floor-1'),'L1484,712','1461,704','L1483,703 L1472,703'))
d=d_of('wall-t7726c'); put('wall-t7726c',d[:d.index(' L1483,702')]+' L1483,703')
d=d_of('wall-t0fb0a'); put('wall-t0fb0a','M1483,703 L1472,703 '+d[d.index('L1461,704'):])
# M-10
C='L1619,1302 L1629,1303 L1638,1302'
put('floor-2',between(d_of('floor-2'),'L1622,1290','1639,1293',C))
d=d_of('wall-tf4614'); put('wall-tf4614',d[:d.index(' L1619,1303')]+' '+C)
d=d_of('wall-ta9ad7'); put('wall-ta9ad7','M1638,1302 '+d[d.index('L1639,1293'):])
# B-8
d=d_of('floor-3'); a=d.index('L256,969'); b=d.index(' L223,951')
put('floor-3','M230,949 L235,956 L245,957 L249,966 '+d[a:b]+' Z')
d=d_of('wall-tcf4f8'); put('wall-tcf4f8','M230,949 L235,956 L245,957 L249,966 '+d[d.index('L256,969'):])
put('wall-112',d_of('wall-112').replace('L237,946 L223,951','L237,946 L230,949 L223,951'))
s,n=re.subn(r'<path id="wall-t8eea5"[^>]*/>\n','',s); assert n==1
s,n=re.subn(r'<g id="tunnel-gustav".*?</g>\n','',s,flags=re.S); assert n==1
open(p,'w').write(s)
