import re,collections
t=collections.OrderedDict()
for l in open('scratch/meshes.txt'):
    p=[x.strip() for x in l.split('|')]
    if len(p)<9 or not p[1].startswith('goz_'): continue
    b=[float(x) for x in p[7].strip('[]').split(',')]; h=[float(x) for x in p[8].split(' to ')]
    k=(p[0],p[1]); 
    if k in t:
        o=t[k]; o[0]=min(o[0],b[0]);o[1]=min(o[1],b[1]);o[2]=max(o[2],b[2]);o[3]=max(o[3],b[3]);o[4]=min(o[4],h[0]);o[5]=max(o[5],h[1])
    else: t[k]=b+h
g=collections.defaultdict(list)
for (i,n),b in t.items(): g[(int((b[1]+b[3])/2//8),int((b[0]+b[2])/2//8))].append((n[4:].replace('_',''),round(b[4]),round(b[5])))
for r in range(19,43):
    print(r*8, ' '.join('%-14s'%(','.join('%s%d-%d'%x for x in g.get((r,c),[])[:1])or '.') for c in range(20,43)))
