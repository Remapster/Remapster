import re
d=open('drawing.svg').read(); s=open('out/decor.svg').read()
p=lambda t:re.findall(r'[-\d.]+,[-\d.]+',t)
sea=set(p(re.search(r'id="water.sea".*? d="([^"]*)"',s).group(1)))
for m in re.finditer(r'<path id="(wall-\d+)"[^>]* d="([^"]*)"',d):
    q=p(m[2]); n=[x for x in q if x not in sea]
    if len(n)<len(q): print(m[1],len(q),'not in the sea outline:',n)
