import re
p='out/decor.svg';s=open(p).read()
A={1:(816,1178,-57,.5),2:(1296.7,854.3,-110,.5),3:(1451.5,913.5,-20,.5),4:(1237.3,1262.7,162,.5),5:(1424.5,1495.3,-112,.5),6:(1565,927.8,-4,.3),7:(1698,992.2,176,.3)}
f=lambda v:f'{round(v,2):g}' if abs(v)<1000 else f'{v:.2f}'.rstrip('0').rstrip('.')
new=''
for i,(x,y,r,k) in A.items():
    t=f'<use id="one-way-{i}" data-layer="decorations" href="#rm-one-way" x="{f(x-44*k)}" y="{f(y-21*k)}" width="{f(112*k)}" height="{f(40*k)}" transform="rotate({r} {f(x)} {f(y)})"/>'
    s,n=re.subn(rf'<use id="one-way-{i}"[^>]*/>',t,s)
    if not n:
        new+=t+'\n'
if new:
    m=re.search(r'<use id="one-way-5"[^>]*/>\n',s); s=s[:m.end()]+new+s[m.end():]
open(p,'w').write(s)
