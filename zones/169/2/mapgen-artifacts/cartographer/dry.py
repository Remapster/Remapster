import re
p='out/drawing.svg'; s=open(p).read(); n=0
def f(m):
    global n
    a,sep,rest=m.group(2).partition(' Z ')
    if sep and ' M' in ' '+rest: n+=rest.count('M'); return m.group(1)+a+' Z"'
    return m.group(0)
s=re.sub(r'(<path id="floor-\d+"[^>]* d=")([^"]+)"',f,s)
assert n==13,n
s,k=re.subn(r'<path id="wall-12[5-8]"[^>]*rm-s-water_edge[^>]*/>\n','',s); assert k==4,k
open(p,'w').write(s)
