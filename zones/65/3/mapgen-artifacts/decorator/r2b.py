import re
b=open('brief.md').read(); p='out/decor.svg'; s=open(p).read()
for k in('west','east'):
    d=re.search(r'\*\*stream-%s-cut\*\*.*?(M[\d, L]+Z)'%k,b)[1]
    print(k, d in open('drawing.svg').read())
    s,n=re.subn(r'(id="water.stream-%s"[^>]* d=")[^"]+'%k,lambda m:m[1]+d,s); assert n==1
open(p,'w').write(s)
