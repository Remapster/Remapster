import re,math
s=open('decor.svg').read()
for i,a in [('guild.west',None),('guild.east',None),('tavern',None),('hostelry',None),('catalyst-shop',0)]:
    d=re.search(r'id="%s"[^>]* d="([^"]+)"'%re.escape(i),s)[1]
    P=[tuple(map(float,p)) for p in re.findall(r'([\d.]+),([\d.]+)',d)]
    # longest side = axis
    E=sorted(((math.dist(p,q),p,q) for p,q in zip(P,P[1:]+P[:1])),reverse=True)
    _,p,q=E[0]; t=math.atan2(q[1]-p[1],q[0]-p[0]); 
    if t<0:t+=math.pi
    c,n=math.cos(t),math.sin(t)
    U=[x*c+y*n for x,y in P];V=[-x*n+y*c for x,y in P]
    u0=(max(U)+min(U))/2;v0=(max(V)+min(V))/2
    print(i,'angle %.1f'%math.degrees(t),'centre %.1f %.1f'%(u0*c-v0*n,u0*n+v0*c),'L %.1f W %.1f'%(max(U)-min(U),max(V)-min(V)))
    print('  ',[(round(u-u0,1),round(v-v0,1)) for u,v in zip(U,V)])
