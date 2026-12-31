import re,json
d=open('drawing.svg').read(); p='out/decor.svg'; s=open(p).read()
R=[(8,13),(32,37),(80,85),(104,109),(152,157),(176,181),(227,232),(251,256),(348,349),(362,363),(390,393),(414,417)]
want=[n for a,b in R for n in range(a,b+1)]; assert len(want)==60
grp=None; by={}
for l in d.splitlines():
    m=re.match(r'<g id="([^"]+)"',l)
    if m: grp=m[1]
    m=re.match(r'<path id="wall-(\d+)".* d="([^"]+)"',l)
    if m and int(m[1]) in want:
        assert m[2].strip().endswith('Z') and m[2].count('M')==1,l
        by.setdefault(grp,[]).append((int(m[1]),m[2]))
assert sum(map(len,by.values()))==60
assert 'pond-' not in s
for g,v in by.items():
    n=1; out=''
    for w,path in v:
        out+=f'<path id="pond-{g}-{n}" data-layer="water" class="rm-f-pond" d="{path}"/>\n'; n+=1
    s,k=re.subn(rf'(<g id="{g}"[^>]*>\n)',lambda m:m[1]+out,s); assert k==1,g
    print(g,len(v))
open(p,'w').write(s)
