import re
A=open('drawing.svg').read()
def bb(i):
    d=re.search(r'<path[^>]*id="%s"[^>]*>'%i,A).group(0); d=re.search(r' d="([^"]*)"',d).group(1)
    print(i,d)
for i in ('floor-456','floor-401','floor-407','floor-405','floor-402','floor-410','floor-314'): bb(i)
