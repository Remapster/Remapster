import re
def paths(f):
    t=open(f).read()
    return t,{re.search(r'\bid="([^"]+)"',m[0])[1]:re.search(r'\bd="([^"]+)"',m[0])[1] for m in re.finditer(r'<path\b[^>]*>',t,re.S) if re.search(r'\bid="',m[0]) and re.search(r'\bd="',m[0])}
P=lambda s:[tuple(map(float,p)) for p in re.findall(r'(-?[\d.]+)[ ,](-?[\d.]+)',s)]
_,dr=paths('drawing.svg')
for f in('map.svg','original.svg'):
    _,mp=paths(f); S=[]
    for w in('ways-west','ways-east'): S.append([P(s) for s in mp[w].split('M')[1:]])
    def ins(x,y,ss):
        x/=4;y/=4;c=False
        for s in ss:
            for (a,b),(e,g) in zip(s,s[1:]+s[:1]):
                if (b>y)!=(g>y) and x<(e-a)*(y-b)/(g-b)+a: c=not c
        return c
    print('##',f)
    for i,d in dr.items():
        if not i.startswith(('wall','ledge')): continue
        h=[];n=0
        for s in d.split('M')[1:]:
            q=P(s)
            if 'Z' in s:q.append(q[0])
            for (a,b),(e,g) in zip(q,q[1:]):
                L=max(1,int(((e-a)**2+(g-b)**2)**.5))
                for k in range(L):
                    x=a+(e-a)*(k+.5)/L;y=b+(g-b)*(k+.5)/L;n+=1
                    if any(ins(x,y,ss) for ss in S):h.append((round(x),round(y)))
        if len(h)>=3: print(i,len(h),'of',n,h[:3],h[-1])
