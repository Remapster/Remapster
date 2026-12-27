import re
p='out/decor.svg';s=open(p).read()
for i in ('stairs.central','stairs.upper-ring'):
    m=re.search(r'<path id="%s"[^>]*?/>'%re.escape(i),s); d=re.search(r' d="([^"]+)"',m[0])[1]
    parts=['M'+q.strip() for q in d.split('M') if q.strip()]
    s=s.replace(m[0],'\n'.join(f'<path id="{i}-{n+1}" data-layer="stairs" class="rm-s-stair" d="{q}"/>' for n,q in enumerate(parts)))
open(p,'w').write(s)
