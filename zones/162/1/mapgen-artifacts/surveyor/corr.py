import re
n=0;L=0
for l in open('views/walls-keep.svg'):
    m=re.search(r' d="([^"]+)"',l)
    if m and 'data-trace="keep"' in l:
        p=[tuple(map(float,q.split(','))) for q in re.findall(r'[-\d.]+,[-\d.]+',m[1])]
        if min(a for a,b in p)>1060 and 960<p[0][1]<1080: n+=1;L+=sum(abs(a[0]-b[0])+abs(a[1]-b[1]) for a,b in zip(p,p[1:]))
print('corridor lines',n,L)
