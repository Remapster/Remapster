import re
s=open('map.svg').read()
i=s.index('id="shading.gen.drops"'); j=s.index('id="shading.gen.holes"')
b=s[i:j]; print(len(b))
for m in re.finditer(r'<(\w+)([^>]*)>',b):
    a=m.group(2); print(m.group(1),re.sub(r' d="([^"]{0,60})[^"]*"',r' d="\1.."',a)[:260])
