import re
s=open('out/drawing.svg').read()
d=re.search(r'id="floor-1".*? d="([^"]+)"',s)[1]
for r in d.split('Z'):
    p=re.findall(r'-?\d+,-?\d+',r)
    if p: print(len(p),p if len(p)<40 else p[:3])
