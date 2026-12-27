p='scratch/decor.py';t=open(p).read()
a=t.index("    p=re.search");b=t.index("    cnt=len(q)")
t=t[:a]+"""    # inner edge of the outline as compose draws it (map units x 4 = px)
    c=re.search(r'id="%s" class="rm-f-ink" d="([^"]+)"'%w,open('scratch/composed-outlines.svg').read())[1]
    subs=[[tuple(4*float(v) for v in a.split(',')) for a in re.findall(r'[-\\d.]+,[-\\d.]+',x)] for x in c.split('Z') if x.strip()]
    c=min(subs,key=lambda r:max(a for a,b in r)-min(a for a,b in r))
    cum=[0]
    for i in range(len(c)): cum.append(cum[-1]+math.dist(c[i],c[(i+1)%len(c)]))
    q=[]
    for k in range(12):
        s0=cum[-1]*k/12;i=max(j for j in range(len(c)) if cum[j]<=s0);f=(s0-cum[i])/((cum[i+1]-cum[i]) or 1)
        u,v=c[i],c[(i+1)%len(c)];q.append((u[0]+(v[0]-u[0])*f,u[1]+(v[1]-u[1])*f))
    cx=sum(a for a,b in q)/12;cy=sum(b for a,b in q)/12
    q=[(a+(a-cx)/math.hypot(a-cx,b-cy)*0.25,b+(b-cy)/math.hypot(a-cx,b-cy)*0.25) for a,b in q]
"""+t[b:]
open(p,'w').write(t)
p='scratch/h.py';t=open(p).read();t=t[:t.index("+[{")]+"\njson.dump(h,open(p,'w'),indent=1)\n";open(p,'w').write(t)
