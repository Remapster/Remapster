import re,math,xml.etree.ElementTree as E
def pts(d):
    subs=[];cur=[]
    toks=re.findall(r'([A-Za-z])|(-?[\d.]+)',d);n=[];c=None
    out=[];nums=[]
    def flush():
        if c and c.upper() in 'ML':
            P=list(zip(nums[::2],nums[1::2]))
            if c=='M': out.append(P)
            elif c=='L': out[-1].extend(P)
            else: print('rel',c)
        elif c in('Z','z'): out[-1].append(out[-1][0])
        elif c: print('cmd',c)
    for a,b in toks:
        if a: flush();c=a;nums=[]
        else: nums.append(float(b))
    flush();return out
def segs(f,all=False):
    r=[]
    for e in E.parse(f).iter():
        if e.tag.endswith('path') and e.get('d') and e.get('id'):
            try: S=pts(e.get('d'))
            except Exception as x: continue
            r.append((e.get('id'),e.get('data-layer') or e.get('class'),S))
    return r
T=[]
for i,l,S in segs('walls.svg'):
    for s in S: T+=list(zip(s,s[1:]))
print(len(T),'traced')
def dist(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1];L=dx*dx+dy*dy
    t=0 if L==0 else max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/L))
    return math.hypot(p[0]-a[0]-t*dx,p[1]-a[1]-t*dy)
for i,l,S in segs('drawing.svg'):
    if not i.startswith(('wall','ledge')): continue
    for s in S:
        run=[]
        for a,b in zip(s,s[1:]):
            n=max(1,int(math.dist(a,b)//3))
            for k in range(n):
                p=(a[0]+(b[0]-a[0])*k/n,a[1]+(b[1]-a[1])*k/n)
                d=min(dist(p,*t) for t in T)
                if d>7: run.append((p,d))
                else:
                    if len(run)>3: print(i,l,len(run)*3,'px',[round(v) for v in run[0][0]+run[-1][0]],round(max(r[1] for r in run)))
                    run=[]
        if len(run)>3: print(i,l,len(run)*3,'px',[round(v) for v in run[0][0]+run[-1][0]],round(max(r[1] for r in run)))
