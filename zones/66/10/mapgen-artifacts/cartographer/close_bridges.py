import re,json
p='out/drawing.svg'; L=open(p).read().split('\n')
f5=next(f for f in json.load(open('findings.json')) if f['id']=='F005') if isinstance(json.load(open('findings.json')),list) else next(f for f in json.load(open('findings.json'))['findings'] if f['id']=='F005')
stubs=set(f5['ids'])
ID=lambda l:(re.search(r' id="([^"]+)"',l) or [0,''])[1]
n=len(L); L=[l for l in L if ID(l) not in stubs]; print('stubs removed',n-len(L))
pts=lambda l:[tuple(map(int,a)) for a in re.findall(r'(-?\d+) (-?\d+)',re.search(r' d="([^"]+)"',l)[1])]
idx={ID(l):i for i,l in enumerate(L) if ID(l)}
bridges=[*range(47,55),*range(113,123),*range(169,177),*range(244,255)]
hid=[pts(l) for l in L if 'data-layer="walls-hidden"' in l]
changed=[]
for b in bridges:
    q=pts(L[idx[f'floor-{b}']]); x0,x1=min(a for a,_ in q),max(a for a,_ in q); y0,y1=min(c for _,c in q),max(c for _,c in q)
    ends=[h[0] for h in hid if all(x0<=x<=x1 and y0<=y<=y1 for x,y in h)]
    if len(ends)!=2: print('!!',b,ends); continue
    A,B=ends; hits={}
    for k,i in idx.items():
        if k.startswith('ledge'):
            P=pts(L[i])
            for e in (0,-1):
                if P[e] in (A,B): hits[P[e]]=(k,e)
    if set(hits)!={A,B}: print('!! no ledge',b,A,B,hits); continue
    k,e=hits[A]; P=pts(L[idx[k]])
    P=P+[B] if e==-1 else [B]+P
    L[idx[k]]=re.sub(r' d="[^"]+"',' d="M'+' L'.join(f'{x} {y}' for x,y in P)+'"',L[idx[k]])
    changed.append(k); print(b,k,hits[B][0],A,B)
open(p,'w').write('\n'.join(L))
print(len(changed),len(set(changed)))
json.dump(sorted(set(changed)),open('scratch/changed.json','w'))
