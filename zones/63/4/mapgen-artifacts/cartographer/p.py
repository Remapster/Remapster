t=open('scratch/build.py').read()
t=t.replace("d=lambda s","""def sm(s):
    p=P(s); r=round; o=f'M{p[0][0]},{p[0][1]}'
    for i in range(len(p)-1):
        a,b,c,e=p[max(i-1,0)],p[i],p[i+1],p[min(i+2,len(p)-1)]
        o+=f' C{r(b[0]+(c[0]-a[0])/6)},{r(b[1]+(c[1]-a[1])/6)} {r(c[0]-(e[0]-b[0])/6)},{r(c[1]-(e[1]-b[1])/6)} {c[0]},{c[1]}'
    return o
d=lambda s""",1).replace('data-layer="walls" d="{d(s)}"/>\' for k,s in enumerate(SHORE)','data-layer="walls" d="{sm(s)}"/>\' for k,s in enumerate(SHORE)')
open('scratch/build.py','w').write(t)
