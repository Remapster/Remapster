import re
p='out/decor.svg'; s=open(p).read()
new={'north':(1024,960),'northeast':(1088,896),'south':(1024,1088),'southwest':(960,1152)}
n=0
out=[]
for l in s.splitlines(True):
    m=re.search(r'id="platform-(northeast|southwest|north|south)(-disc|-post-\d)?"',l)
    if not m: out.append(l); continue
    n+=1
    if not m[2]:
        x,y=new[m[1]]
        out.append(f'<use id="teleporter-{m[1]}" data-layer="landmarks" href="#rm-teleporter-aht-urhgan" x="{x-10}" y="{y-10}" width="20" height="20"/>\n')
assert n==16,n
open(p,'w').write(''.join(out))
