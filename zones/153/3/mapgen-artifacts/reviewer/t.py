import re
s=open('map.svg').read()
for i in ('tone.L0.b0','tone.L0.b1'):
    t=re.search(r'<path id="%s"[^>]* d="([^"]*)"'%re.escape(i),s)
    print(i,s[t.start():t.start()+60])
    for sp in t.group(1).split('M')[1:]:
        v=[tuple(4*float(x) for x in p.split(',')) for p in re.findall(r'[-\d.]+,[-\d.]+',sp)]
        xs,ys=zip(*v); print('  ',len(v),round(min(xs)),round(min(ys)),round(max(xs)),round(max(ys)))
g=re.search(r'<g id="terrain.gen.tone".*?</g>',s,re.S); print(g.group(0)[:400])
