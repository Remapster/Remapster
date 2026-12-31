import re
p='out/drawing.svg'; s=open(p).read()
nf=16; nw=37
def f(m):
    global nf,nw
    if 'floor' in m[1]: r=f'floor-{nf}'; nf+=1
    else: r=f'wall-{nw}'; nw+=1
    print(m[1],'->',r); return f'id="{r}"'
s=re.sub(r'id="((?:tower-ledge|grille)-[^"]*)"',f,s)
open(p,'w').write(s)
