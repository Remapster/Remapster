import re,collections
d=collections.defaultdict(lambda:[set(),1e9,-1e9])
for l in open('scratch/meshes.txt'):
    p=[x.strip() for x in l.split('|')]
    if len(p)<9 or not re.match(r'\d+:\d+',p[0]): continue
    a,b=map(float,p[8].split(' to '))
    k=(re.sub(r'_[a-z]?\d+.*$','',p[1])[:9], 'low' if b<-5 else 'straddle' if a<-5 else 'up')
    e=d[k]; e[0].add(p[0]); e[1]=min(e[1],a); e[2]=max(e[2],b)
for k,e in sorted(d.items()): print(k,len(e[0]),e[1],e[2])
