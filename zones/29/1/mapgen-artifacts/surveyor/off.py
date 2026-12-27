import re,collections
def load(f):
    d={}
    for l in open(f):
        p=[x.strip() for x in l.split('|')]
        if len(p)<9: continue
        m=re.match(r'\[(.*)\]',p[7])
        if not m: continue
        b=list(map(float,m[1].split(',')))
        h=float(p[8].split()[0])
        k=p[0]
        if k in d:
            o=d[k]; d[k]=(p[1],[min(o[1][0],b[0]),min(o[1][1],b[1]),max(o[1][2],b[2]),max(o[1][3],b[3])],min(o[2],h))
        else: d[k]=(p[1],b,h)
    return d
z=load('scratch/zone.txt'); own=load('scratch/meshes.txt')
print('zone objects',len(z),'own',len(own))
big=[(k,n,b,h) for k,(n,b,h) in z.items() if n[:3] in('md_','nr_')]
c=lambda b:((b[0]+b[2])/2,(b[1]+b[3])/2)
S=[r for r in big if r[0] in own]; N=[r for r in big if r[0] not in own]
print('terrain S',len(S),'N',len(N),'west of 140 & v>240:',[r[:3] for r in z.items() if r[1][1][0]<139 and r[1][1][1]>240][:5])
v=collections.Counter()
by=collections.defaultdict(list)
for r in S: by[r[1]].append(r)
for r in N:
    for s in by[r[1]]:
        a,b=c(r[2]),c(s[2]); v[(round(b[0]-a[0]),round(b[1]-a[1]),round(s[3]-r[3]))]+=1
print(v.most_common(6))
du,dv,dh=v.most_common(1)[0][0]
miss=[]
for r in N:
    a=c(r[2])
    if not any(abs(c(s[2])[0]-a[0]-du)<1.5 and abs(c(s[2])[1]-a[1]-dv)<1.5 for s in by[r[1]]): miss.append((round(a[0]+du),round(a[1]+dv),r[1],r[3]))
print('north terrain pieces with no partner in south',len(miss))
g=collections.Counter((m[0]//16*16,m[1]//16*16) for m in miss)
print(sorted(g.items()))
