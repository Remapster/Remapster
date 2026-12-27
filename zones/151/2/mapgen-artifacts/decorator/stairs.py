import re
# id, group, axis the climb runs along, from, to, side a, side b (px; from the height profiles)
F=[("stairs-north-1","north-passage","y",842,891,1114,1126),
("stairs-north-2","north-passage","y",778,827,1114,1126),
("stairs-north-3","north-passage","y",741,766,1114,1126),
("stairs-north-4","north-passage","x",1088,1111,730,742),
("stairs-north-5","north-passage","x",1034,1081,730,742),
("stairs-north-6","north-passage","x",995,1022,730,742),
("stairs-north-7","north-passage","y",743,765,986,998),
("stairs-west-1","west-passage","y",1090,1115,730,742),
("stairs-west-2","west-passage","x",743,765,1114,1126),
("stairs-west-3","west-passage","x",773,823,1114,1126),
("stairs-east-1","east-passage","y",998,1018,1306,1318),
("stairs-east-2","east-passage","x",1282,1306,986,998)]
s=open("out/decor.svg").read()
s=re.sub(r'(<style id="rm-tokens">\n).*?(</style>)',lambda m:m[1]+open("style/tokens.css").read().rstrip()+"\n"+m[2],s,flags=re.S)
s=re.sub(r'<path id="stairs-[^\n]*\n','',s)
for i,g,ax,a,b,p,q in F:
    n=round((b-a)/5); pos=[round(a+(b-a)*k/n) for k in range(n+1)]
    d=" ".join(f"M{p},{v} L{q},{v}" if ax=="y" else f"M{v},{p} L{v},{q}" for v in pos)
    s=re.sub(rf'(<g id="{g}"[^>]*>\n)(.*?)(</g>)',lambda m:m[1]+m[2]+f'<path id="{i}" data-layer="stairs" class="rm-s-stair" d="{d}"/>\n'+m[3],s,count=1,flags=re.S)
s=s.replace('data-layer="decorations" class="rm-s-decoration"','data-layer="decorations" class="rm-f-paper rm-s-decoration"')
open("out/decor.svg","w").write(s)
