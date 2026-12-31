import re,sys
t=open('out/drawing.svg').read()
B=[(715,890,770,965),(780,1145,830,1220),(900,1215,945,1282),(1095,1278,1140,1346),(830,958,892,995),(1120,840,1172,885)]
for x0,y0,x1,y1 in B:
    print('==',x0,y0,x1,y1)
    for m in re.finditer(r'<path id="([^"]+)" class="([^"]+)"[^>]*? d="([^"]*)"',t):
        P=[tuple(map(int,p.split(','))) for p in re.findall(r'\d+,\d+',m[3])]
        s=[(k,)+p for k,p in enumerate(P) if x0<=p[0]<=x1 and y0<=p[1]<=y1]
        if s: print(m[1],len(P),' '.join('%d:%d,%d'%q for q in s))
