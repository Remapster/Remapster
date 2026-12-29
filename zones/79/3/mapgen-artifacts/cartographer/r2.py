import re,json
p='out/drawing.svg'; s=open(p).read()
ext={117:[[(1984,764)],[(1984,861)]],118:[[(1984,892)],[(1984,922)]],123:[[(1984,1092)],[(1984,1240)]],129:[[(1192,1982)],[(1218,1982)]],138:[[(1984,1432)],[(1984,1606)]],139:[[(1690,1982)],[(1738,1968),(1726,1982)]],140:[[(1984,1894)],[(1984,1957)]],141:[[(1984,1762)],[(1984,1874)]]}
full=[102,104,105,110,112,117,118,119,120,121,122,123,124,128,129,138,139,140,141]
f=lambda q:' L'.join(f'{x},{y}' for x,y in q)
for n in full:
    m=re.search(rf'<path id="wall-{n}"[^>]*>',s); t=u=m[0]
    t=t.replace(' data-unreached="1"',''); assert t!=u
    if n in ext:
        d=re.search(r' d="([^"]*)"',t)[1]; P=[tuple(map(int,x.split(','))) for x in re.findall(r'\d+,\d+',d)]; assert 'Z' not in d
        h=lambda a,b:((a[0]-b[0])**2+(a[1]-b[1])**2)**.5
        e,g=ext[n]
        if h(P[0],e[0])+h(P[-1],g[0])>h(P[0],g[0])+h(P[-1],e[0]): e,g=g,e
        print(n,P[0],e,P[-1],g); P=e[::-1]+P+g
        t=t.replace(d,'M'+f(P))
    s=s.replace(u,t)
open(p,'w').write(s); print(s.count('data-unreached'))
