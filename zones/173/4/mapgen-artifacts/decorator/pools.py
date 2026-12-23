import re
s=open('drawing.svg').read(); o=open('out/decor.svg').read()
for g in re.findall(r'<g id="([^"]+)"[^>]*>(.*?)</g>',s,re.S):
    out=''
    for m in re.finditer(r'<path id="wall-(\d+)" class="rm-s-water_edge"[^>]* d="([^"]+)"',g[1]):
        out+=f'<path id="water-pool-{m[1]}" class="rm-f-water" data-layer="water" d="{m[2]}"/>\n'
    for i,n in (('wall-1','north'),('wall-2','south')):
        m=re.search(rf'<path id="{i}" [^>]* d="([^"]+)"',g[1])
        if m: out+=f'<path id="chasm-{n}" class="rm-f-water" data-layer="water" d="{m[1]}"/>\n'
    o=re.sub(rf'(<g id="{g[0]}"[^>]*>\n)',lambda k:k[1]+out,o)
open('out/decor.svg','w').write(o); print(o.count('data-layer="water"'))
