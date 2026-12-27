import re
s=open('drawing.svg').read()
for m in re.finditer(r'<path id="([^"]+)" class="rm-(\S+)"[^>]* d="([^"]*)"',s):
    if m[2].startswith('f-') and 'far-east' : continue
    for r in m[3].split('M')[1:]:
        p=[tuple(map(float,q)) for q in re.findall(r'([\d.]+),([\d.]+)',r)]
        if max(x for x,y in p)>1960 and 'Z' not in r and (p[0][0]>1960 or p[-1][0]>1960): print(m[1],p if len(p)<9 else (p[0],p[1],'..',p[-2],p[-1]))
