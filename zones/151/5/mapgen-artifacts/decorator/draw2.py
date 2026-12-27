import re
p=open('out/decor.svg').read()
tok=open('style/tokens.css').read()
p=re.sub(r'(<style id="rm-tokens">\n).*?(</style>)',lambda m:m[1]+tok.rstrip()+'\n'+m[2],p,flags=re.S)
p=re.sub(r'<path id="palm-\d".*?/>\n','',p)
p=re.sub(r'<(path|use) id="(pool-edge|palm)[^>]*/>\n','',p)
p=re.sub(r'(id="island-tower"[^>]*class=")[^"]*','\\1rm-f-paper',p)
w=re.search(r'id="water.pool"[^>]* d="M([^"]*)"',p)[1]
pts=w.replace(' Z','').split(' L')
a=pts.index('1102,988'); b=pts.index('1098,996')
new=''
for i,q in (('north',pts[:a+1]),('south',pts[b:])):
    new+=f'<path id="pool-edge-{i}" data-layer="water" class="rm-s-water_edge" d="M'+' L'.join(q)+'"/>\n'
for i,(x,y,k) in enumerate([(1078,1079,.92)],1):
    new+=f'<use id="palm-{i}" data-layer="decorations" href="#rm-palm" x="{x-24*k:.1f}" y="{y-50*k:.1f}" width="{48*k:.1f}" height="{52*k:.1f}"/>\n'
p=p.replace('<path id="island-tower"',new+'<path id="island-tower"',1)
open('out/decor.svg','w').write(p)
