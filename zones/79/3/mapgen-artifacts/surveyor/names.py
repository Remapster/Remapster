import re,collections
d=collections.OrderedDict()
for l in open('scratch/meshes.txt'):
    p=[x.strip() for x in l.split('|')]
    if len(p)<9 or not re.match(r'\d+:\d+',p[0]): continue
    b=[float(x) for x in p[7].strip('[]').split(',')]
    h=[float(x) for x in p[8].split(' to ')]
    e=d.setdefault(p[1],[0,set(),99,-99,0]); e[0]+=1;e[1].add(p[0]);e[2]=min(e[2],h[0]);e[3]=max(e[3],h[1]);e[4]=max(e[4],b[2]-b[0],b[3]-b[1])
for k,e in sorted(d.items()): print(k,'rows',e[0],'objs',len(e[1]),'h',e[2],e[3],'maxsize',round(e[4],1),sorted(e[1])[:4])
