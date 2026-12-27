import re
s=open('map.svg').read()
for i in ('rm-drops','rm-edge','rm-clip-floor','rm-clip-natural'):
    m=re.search(r'<(mask|clipPath)[^>]*id="%s".*?</\1>'%i,s,re.S)
    print(i, (m.group(0)[:900]+' ... len %d'%len(m.group(0))) if m else None)
for m in re.finditer(r'(blend-mode|#drops|#tone|shading)[^}<]{0,200}',s): print(m.group(0)[:220])
i=s.find('<g id="tone"'); print(s[i:i+120]); 
for m in re.finditer(r'<path id="tone[^>]*>',s): print(m.group(0)[:80], m.group(0)[-200:], len(m.group(0)))
