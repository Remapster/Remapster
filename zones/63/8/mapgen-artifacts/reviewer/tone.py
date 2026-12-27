import re
s=open('map.svg').read()
for m in re.finditer(r'<path id="(tone[^"]*)"([^>]*)>',s):
    a=m.group(2); d=re.search(r' d="([^"]*)"',a).group(1)
    n=[float(x) for x in re.findall(r'-?\d+\.?\d*',d)]
    print(m.group(1),re.sub(r' d="[^"]*"','',a)[:200],'px box',min(n[::2])*4,min(n[1::2])*4,max(n[::2])*4,max(n[1::2])*4)
i=s.find('id="tone"'); print(s[i-100:i+100]); print(re.findall(r'viewBox="[^"]*"',s)[:2])
print(re.findall(r'<g id="shading"[^>]*>',s))
from PIL import Image
im=Image.open('views/map-64-64-1984-1984-x1.png').convert('RGB')
from collections import Counter
c=Counter(im.crop((500,450,1450,1520)).getdata()); print([('#%02x%02x%02x'%k,v) for k,v in c.most_common(14)])
h=Image.open('heightmap.cave.webp'); print(h.size,h.mode)
