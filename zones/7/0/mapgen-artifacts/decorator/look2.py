import re
s=open('preview/map.svg').read()
i=s.index('id="walls.gen.L0"'); print(s[i:i+900])
order=[m[1] for m in re.finditer(r'<g id="([a-z]+)" inkscape:groupmode="layer"',s)]; print(order)
m=re.search(r'<path[^>]*id="wall-5\d\d"[^>]*>|<g id="wall-5\d\d"[^>]*>.{0,900}',s,re.S); print(m[0][:900])
print([m for m in re.findall(r'class="(rm-f-[a-z_]+|rm-s-[a-z_]+)"',s)][:5])
for k in ('decorations.gen.decor','landmarks.gen'): 
  j=s.find('id="%s"'%k); print(k,j,s[j-50:j+250])
