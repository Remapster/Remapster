import re,sys
# id, X, Y, deg, K
A=[('east',815,660,0,.4),('south-east',783,724,45,.4),('south',749,751,45,float(sys.argv[1]) if len(sys.argv)>1 else .4)]
s=open('out/decor.svg').read()
s=re.sub(r'<use id="drop\.plateau-[^>]*/>\n','',s)
r=lambda v:f'{v:.2f}'.rstrip('0').rstrip('.')
n=''.join(f'<use id="drop.plateau-{i}" data-layer="decorations" href="#rm-one-way" x="{r(X-44*k)}" y="{r(Y-21*k)}" width="{r(112*k)}" height="{r(40*k)}"'+(f' transform="rotate({d} {X} {Y})"' if d else '')+'/>\n' for i,X,Y,d,k in A)
m=re.search(r'<use id="mound\.i9\.door"[^>]*/>\n',s)
open('out/decor.svg','w').write(s[:m.end()]+n+s[m.end():]);print(n)
