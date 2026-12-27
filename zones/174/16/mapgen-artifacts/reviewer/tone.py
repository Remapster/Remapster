import re
s=open('map.svg').read()
i=s.index('<g id="tone"'); seg=s[i:s.index('<g id="shading.gen.drops"')]
for m in re.finditer(r'<(path|rect|image)([^>]*)>',seg):
    a=m.group(2); d=re.search(r' d="([^"]*)"',a)
    n=[float(v)*4 for v in re.findall(r'-?\d+\.?\d*',d.group(1))] if d else []
    print(re.sub(r' d="[^"]*"','',a)[:200], (min(n[::2]),min(n[1::2]),max(n[::2]),max(n[1::2])) if n else '')
print(seg[:200])
