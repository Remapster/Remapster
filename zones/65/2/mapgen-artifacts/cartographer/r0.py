import re,json
p='out/drawing.svg'; s=open(p).read()
m=re.search(r'<path id="wall-1" [^>]*? d="(M[^"]*)"',s); d=m.group(1)
print('subpaths',d.count('M'),'Z',d.count('Z'),d[:12],d[-12:])
assert d.startswith('M1152,742 ') and d.endswith(' L1152,730') and d.count('M')==1
s=s.replace(d,d+' Z',1)
s,n=re.subn(r'<path id="floor-2"[^>]*/>\n','',s); assert n==1
open(p,'w').write(s)
