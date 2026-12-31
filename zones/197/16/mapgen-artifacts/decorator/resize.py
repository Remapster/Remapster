import re
f='out/decor.svg';s=open(f).read()
for i,X,Y,K,A,m in [('north',1033,885,.6,148,1),('west',907,949.8,.6,136,1),('south',1097,1038,.6,196,-1)]:
    t=f'rotate({A} {X} {Y})'+(f' translate(0 {round(2*Y,2)}) scale(1 -1)' if m<0 else '')
    n=f'<use href="#rm-one-way" id="one-way.{i}" data-layer="decorations" x="{round(X-44*K,2)}" y="{round(Y-21*K,2)}" width="{round(112*K,2)}" height="{round(40*K,2)}" transform="{t}"/>'
    s,c=re.subn(rf'<use [^>]*id="one-way\.{i}"[^>]*/>',n,s);assert c==1
open(f,'w').write(s)
