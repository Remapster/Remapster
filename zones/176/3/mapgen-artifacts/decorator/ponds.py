import re
d=open('drawing.svg').read(); p='out/decor.svg'; s=open(p).read()
def path(i): return re.search(r'<path id="%s"[^>]* d="([^"]+)"'%i,d).group(1)
for area,i,w in [('grotto','south-west','wall-21'),('grotto','south-middle','wall-22'),('grotto','north-east','wall-23'),('grotto','east','wall-24'),('west-pool','west','wall-10'),('deck-chamber','deck','wall-25')]:
    pid='water.pond-'+i
    assert pid not in s
    s=re.sub(r'(<g id="%s"[^>]*>\n)'%area, lambda m:m.group(1)+'<path id="%s" data-layer="water" class="rm-f-pond" d="%s"/>\n'%(pid,path(w)),s)
open(p,'w').write(s)
