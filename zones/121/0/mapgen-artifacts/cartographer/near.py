import re
s=open('out/drawing.svg').read()
for m in re.finditer(r'<path id="([^"]+)"[^>]*? d="([^"]*)"',s):
  pts=[tuple(map(int,p.split(','))) for p in re.findall(r'\d+,\d+',m[2])]
  for n,b in dict(F8=(695,955,735,995),G9=(860,1140,905,1182),H11=(985,1335,1027,1372)).items():
    k=[(i,p) for i,p in enumerate(pts) if b[0]<=p[0]<=b[2] and b[1]<=p[1]<=b[3]]
    if k: print(n,m[1],k)
