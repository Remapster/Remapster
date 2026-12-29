import re,subprocess
s=open('scratch/build.py').read()
s=s.replace("mir=lambda","""def curve(p):
    q=[p[0]]+p+[p[-1]];o=f'M{f(p[0][0])} {f(p[0][1])}'
    for i in range(1,len(q)-2):
        a,b,c,d=q[i-1:i+3]
        o+=f' C{f(b[0]+(c[0]-a[0])/6)} {f(b[1]+(c[1]-a[1])/6)} {f(c[0]-(d[0]-b[0])/6)} {f(c[1]-(d[1]-b[1])/6)} {f(c[0])} {f(c[1])}'
    return o
mir=lambda""",1)
s=s.replace("""class="{cls}" d="{path(p)}"/>')""","""class="{cls}"{' data-unreached="1"' if area=='surroundings' else ''} d="{curve(p) if area=='surroundings' and id not in ('terrace-8',) else path(p)}"/>')""",1)
w=re.search(r'id="wall-295"[^>]* d="M([^"]+)"',open('drawing.svg').read())[1]
P=[tuple(map(float,x.split())) for x in w.split(' L')]
P=[p for p in P if p[1]<600 and p[0]>=915]
P=sorted(P,key=lambda p:-p[0]); i=min(range(len(P)),key=lambda i:P[i][1]); P=P[:i+1]
print(P)
s=s.replace("L=[(1012,594),(980,586),(945,575),(918,565)","L=["+','.join(f'({x:g},{y:g})' for x,y in P))
x,y=P[0]
s=s.replace("arch=[(1012,594)",f"arch=[({x:g},{y:g})").replace("(918,565)]",f"({P[-1][0]:g},{P[-1][1]:g})]").replace("C(s,45,25)","C(s,45,24)")
open('scratch/build.py','w').write(s)
