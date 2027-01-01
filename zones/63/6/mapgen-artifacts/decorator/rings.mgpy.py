import re
d=open('drawing.svg').read(); p='out/decor.svg'; s=open(p).read()
def path(t,i): return re.search(r'<path id="%s"[^>]* d="([^"]*)"'%i,t).group(1)
for lava,ring,rock in (('lava-pit-10','wall-36','wall-43'),('lava-pit-11','wall-37','wall-44'),('lava-pit-14','wall-38','wall-45')):
    old=path(s,lava); new=path(d,ring)+' '+path(d,rock)
    assert s.count(old)==1
    s=s.replace(old,new); print(lava,new)
open(p,'w').write(s)
