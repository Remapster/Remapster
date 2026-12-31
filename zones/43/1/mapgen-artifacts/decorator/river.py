import re
t=open('drawing.svg').read();o=open('out/decor.svg').read()
allp={}
for m in re.finditer(r'<path[^>]*>',t):
    i=re.search(r'id="([^"]*)"',m[0]);d=re.search(r' d="([^"]*)"',m[0])
    for p in re.findall(r'(\d+),(\d+)',d[1]): allp.setdefault(tuple(map(int,p)),[]).append(i and i[1])
r=[tuple(map(int,p)) for p in re.findall(r'(\d+),(\d+)',re.search(r'id="water-river"[^>]*? d="([^"]*)"',o)[1])]
print(len(r),[p for p in r if p not in allp])
