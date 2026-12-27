import re,json
s={}
for l in open('scratch/meshes.txt'):
    p=[x.strip() for x in l.split('|')]
    if len(p)<9 or not re.search(r'con_w0\d_h',p[1]): continue
    b=json.loads(p[7]); h=[float(x) for x in p[8].split(' to ')]
    q=s.setdefault(p[0],[p[1],b[:],h[:]])
    q[1]=[min(q[1][0],b[0]),min(q[1][1],b[1]),max(q[1][2],b[2]),max(q[1][3],b[3])]
    q[2]=[min(q[2][0],h[0]),max(q[2][1],h[1])]
from collections import defaultdict
d=defaultdict(list)
for i,(n,b,h) in s.items(): d[n].append((h[1]-h[0],(b[2]-b[0])))
for n,v in sorted(d.items()): print(n,len(v),'height max %.1f width max %.1f'%(max(x[0] for x in v),max(x[1] for x in v)))
ids=[]
for i,(n,b,h) in sorted(s.items()):
    u,v=(b[0]+b[2])/2,(b[1]+b[3])/2
    if h[1]-h[0]>5 and 184<u<300 and v>330 and not(216<u<245 and v>384):
        ids.append(i); print(i,n,b,h)
print(json.dumps(ids))
