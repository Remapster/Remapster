import re
p="out/drawing.svg";s=open(p).read()
el=lambda i:re.search(r'<path id="%s"[^>]*/>'%re.escape(i),s)[0]
def sub(i,a,b):
    global s
    t=el(i);assert t.count(a)==1,(i,a,t.count(a));s=s.replace(t,t.replace(a,b))
L=lambda q:" L".join("%d,%d"%c for c in q)
# name, wall, mud floor, plateau rings, bank before, top A, foot A, foot B, top B, bank after (order of the wall line)
R=[("wall-21","floor-3",(1297,869),(1299,870),(1305,865),(1310,869),(1303,875),(1306,878)),
("wall-22","floor-3",(1233,933),(1235,934),(1241,929),(1246,933),(1239,939),(1242,942)),
("wall-19","floor-3",(1380,943),(1383,942),(1377,936),(1381,931),(1388,937),(1390,934)),
("wall-33","floor-4",(681,1228),(667,1232),(672,1238),(668,1243),(662,1237),(659,1241))]
W=max(int(x) for x in re.findall(r'id="wall-(\d+)"',s));F=max(int(x) for x in re.findall(r'id="floor-(\d+)"',s))
for w,mud,b0,tA,fA,fB,tB,b1 in R:
    old=[b0,(667,1233),b1] if w=="wall-33" else [b0,b1]
    # mud floor goes round the ramp, the plateau keeps the top edge
    for fl,mid in ((mud,[tA,fA,fB,tB]),("floor-1",[tA,tB])):
        t=el(fl);n=0
        for o,m in ((old,mid),(old[::-1],mid[::-1])):
            for sep in (" L",):
                a=L(o)
                if re.search(re.escape(a)+r'(?!\d)',t): n+=1;sub(fl,a,L([o[0]]+m+[o[-1]]))
        assert n==1,(w,fl,n)
    t=el(w);d=re.search(r' d="([^"]*)"',t)[1];a=L(old);assert d.count(a)==1,(w,a)
    i=d.index(a);first=d[:i]+L([b0,tA]);second="M"+L([tB,b1])+d[i+len(a):]
    assert 'Z' not in d
    W+=1;new=t.replace(d,first)+"\n"+t.replace(d,second).replace(f'id="{w}"',f'id="wall-{W}"')
    F+=1;new+=f'\n<path id="floor-{F}" class="rm-f-floor_built" data-layer="floor-L0" d="M{L([tA,fA,fB,tB])}Z"/>'
    for q in ([tA,fA],[tB,fB]):
        W+=1;new+=f'\n<path id="wall-{W}" class="rm-s-wall_built" data-layer="walls" d="M{L(q)}"/>'
    s=s.replace(t,new);print(w,"->",W-2,"ramp floor",F,"sides",W-1,W)
open(p,"w").write(s)
