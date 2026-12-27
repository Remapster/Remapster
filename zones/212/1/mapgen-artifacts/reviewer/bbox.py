import re
s=open('map.svg').read()
d=re.search(r'<path id="tone\.L0\.b0"[^>]* d="([^"]*)"',s).group(1)
p=[tuple(map(float,x.split(','))) for x in re.findall(r'[-\d.]+,[-\d.]+',d)]
print(min(x for x,_ in p)*4,min(y for _,y in p)*4,max(x for x,_ in p)*4,max(y for _,y in p)*4,len(p), d.count('M'))
