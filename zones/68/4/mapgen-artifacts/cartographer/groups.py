import re
s=open('preview/map.svg').read(); print(len(s))
for m in re.finditer(r'<(g|filter|mask|clipPath|image|linearGradient|radialGradient)\b[^>]*>',s): print(m.start(),m.group(0)[:170])
print({k:s.count(k) for k in ('tone','height','relief','shade')})
for m in list(re.finditer('tone|relief',s))[:12]: print(s[max(0,m.start()-100):m.start()+150].replace('\n',' '))
