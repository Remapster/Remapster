import re,sys
t=open('out/drawing.svg').read()
i=sys.argv[1]; x0,y0,x1,y1=map(int,sys.argv[2:])
d=re.search(r'<path id="%s"[^>]* d="([^"]*)"'%i,t).group(1)
for s,sub in enumerate([x for x in d.split('M') if x]):
    p=[tuple(map(int,q)) for q in re.findall(r'(-?\d+),(-?\d+)',sub)]
    o=[(k,)+a for k,a in enumerate(p) if x0<=a[0]<=x1 and y0<=a[1]<=y1]
    if o: print(i,'sub',s,'n',len(p),'Z' in sub,o)
