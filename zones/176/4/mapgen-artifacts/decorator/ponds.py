import re,json
s=open('drawing.svg').read()
d=re.search(r'id="floor-1".*? d="([^"]+)"',s).group(1)
subs=[p.strip() for p in re.findall(r'M[^M]+',d)]
def hole(x0,y0):
    for p in subs[1:]:
        q=[tuple(map(float,a.split(','))) for a in re.findall(r'[-\d.]+,[-\d.]+',p)]
        if (min(a[0] for a in q),min(a[1] for a in q))==(x0,y0): return p
    raise SystemExit((x0,y0))
t=[h['text'] for h in json.load(open('scratch/po.json'))][0] if 0 else re.search(r'\*\*pond-outlines\*\*.*',open('brief.md').read()).group(0)
def given(name,end):
    a=t.index(name+': M')+len(name)+2
    b=t.find(end,a) if end else len(t)
    return t[a:b].strip().rstrip('.')
ch=given('Big chamber L-8','Way to'); way=given('Way to 176/5','Hall H-11'); hall=given('Hall H-11','South-west'); sw=given('South-west pool E-11',None)
def el(i,d): return f'<path id="{i}" data-layer="water" class="rm-f-pond" fill-rule="evenodd" d="{d}"/>\n'
o=open('out/decor.svg').read()
o=re.sub(r'<circle id="mound-.*?/>\n','',o)
o=re.sub(r'<path id="south-west-pool".*?/>\n',lambda m:el('south-west-pool',sw)+el('pond-west',hole(589,1266)),o)
def ins(o,g,x): return re.sub(r'(<g id="%s"[^>]*>\n)'%g,lambda m:m.group(1)+x,o)
o=ins(o,'north-caves',el('pond-chamber',ch)+el('pond-chamber-west',hole(1396,930))+el('pond-passage',way))
o=ins(o,'crossings',''.join(el('pond-'+n,hole(x,y)) for n,x,y in [('nw',711,973),('n',839,973),('ne',967,973),('sw',711,1138),('s',839,1138),('se',967,1138)]))
o=ins(o,'hall',el('pond-hall',hall))
K=.65
def arr(m):
    X,Y=map(float,re.search(r'rotate\(\S+ (\S+) (\S+)\)',m.group(0)).groups())
    r=re.sub(r' x="[^"]*" y="[^"]*" width="112" height="40"',f' x="{X-44*K:g}" y="{Y-21*K:g}" width="72.8" height="26"',m.group(0)); return r
o=re.sub(r'<use id="drop-[^>]*width="112"[^>]*/>',arr,o)
open('out/decor.svg','w').write(o)
