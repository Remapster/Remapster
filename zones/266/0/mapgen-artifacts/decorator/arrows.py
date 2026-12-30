import re
# id, group, X, Y, K, vertical
A=[("climb-d8","west",551,1022,.65,1),("climb-g10","west-camps",858,1288,.4,1),("climb-e10","southwest",665,1341,.65,1),
("climb-i11","east-camps",1177,1352,.65,1),("climb-k10","east",1433,1276,.65,1),("climb-l11","east",1574,1353,.4,1),
("climb-k7","northeast-terraces",1369,840,.65,1),("climb-g7","shaft-terrace",864,838,.3,1),("climb-e6","northwest-terraces",612,778,.5,0),
("climb-e12","southwest",664,1481,.5,0),("climb-k7-east","northeast-terraces",1433,957,.5,0),("climb-k5","northeast-terraces",1433,700,.65,0)]
p="out/decor.svg"; s=open(p).read()
s=re.sub(r'<use id="climb-[^>]*/>\n','',s)
f=lambda v:("%.1f"%v).rstrip("0").rstrip(".")
for i,g,X,Y,K,v in A:
    t=f' transform="rotate(90 {X} {Y})"' if v else ''
    u=f'<use id="{i}" data-layer="decorations" href="#rm-two-way" x="{f(X-56*K)}" y="{f(Y-20*K)}" width="{f(112*K)}" height="{f(40*K)}"{t}/>\n'
    m=re.search(r'<g id="%s"[^>]*>.*?(?=</g>)'%g,s,re.S)
    s=s[:m.end()]+u+s[m.end():]
open(p,"w").write(s)
