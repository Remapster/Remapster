import re,subprocess,math
s=open('drawing.svg').read()
for m in re.finditer(r'id="(ledge-\d+)".*?points="([^"]+)"',s):
    P=[tuple(map(float,p.split(','))) for p in m[2].split()]
    print(m[1])
    for (a,b),(c,d) in zip(P,P[1:]):
        L=math.hypot(c-a,d-b); x,y=(a+c)/2,(b+d)/2; nx,ny=-(d-b)/L*8,(c-a)/L*8
        o=subprocess.run(['./mgpy','measure.py','profile',*map(lambda v:f'{v:.1f}',(x-nx,y-ny,x+nx,y+ny)),'--n','8'],capture_output=True,text=True)
        print('  %d,%d'%(x,y),' '.join(l.split()[-2] for l in o.stdout.splitlines()[2:]) or o.stderr[-200:])
