import json,sys,math
t,n=sys.argv[1:]
d=json.load(open('scratch/p.json'))
s=d.get('samples') or d.get('points') or d.get('profile')
if s is None: print(list(d)); sys.exit()
def g(r,*k):
    for x in k:
        if x in r:return r[x]
P=[]
for r in s:
    h=r.get(t) if t in r else (r.get('heights') or r.get('h') or {}).get(t)
    P.append((g(r,'yalm','dist','len_yalm','along_yalm'),h,g(r,'u','x'),g(r,'v','y')))
if P[0][0] is None: print(s[0]); sys.exit()
P=[p for p in P if p[1] is not None]
b=max(((abs(q[1]-p[1]),p,q) for i,p in enumerate(P) for q in P[i+1:] if q[0]-p[0]<=2.2),default=None)
print(n,'max rise %.1f'%b[0],b[1][2:],b[2][2:],'total %.1f'%(P[-1][1]-P[0][1]))
