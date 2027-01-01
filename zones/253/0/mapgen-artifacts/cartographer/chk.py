import re
P=[(580,1045),(650,1082),(644,1098),(804,1354),(890,1302),(842,1306),(885,1316),(854,1338)]
s=open('out/drawing.svg').read()
for t in re.findall(r'<(?:path|polygon|polyline|line|rect|circle|ellipse)\b[^>]*>',s):
    i=re.search(r'\bid="([^"]*)"',t); d=re.search(r'(?:\sd|points)="([^"]*)"',t)
    if not d: print('nod',t[:200]); continue
    if re.search(r'[a-z]',d[1].replace('Z','')): print('rel',i and i[1])
    for k,sub in enumerate(re.split(r'(?=M)',d[1])):
        n=[float(x) for x in re.findall(r'-?[\d.]+',sub)]
        pts=list(zip(n[::2],n[1::2]))
        if not pts: continue
        for p in P:
            m=min(((x-p[0])**2+(y-p[1])**2)**.5 for x,y in pts)
            if m<26: print(p,i and i[1],k,round(m),re.search('data-layer="[^"]*"',t)[0] if 'data-layer' in t else '',sub[:300])
