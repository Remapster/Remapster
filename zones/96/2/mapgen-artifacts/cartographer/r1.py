import re,json,sys
sys.path.insert(0,'scratch')
f='out/drawing.svg'; s=open(f).read()
P=lambda t:[tuple(map(int,p.split(','))) for p in t.split()]
D=lambda p,z=True:'M'+' L'.join('%d,%d'%q for q in p)+(' Z' if z else '')
def el(i): return re.search(r'<path id="%s"[^>]*/>'%i,s).group(0)
def sub(i,fn):
    global s; o=el(i); n=fn(o); assert n!=o,i; s=s.replace(o,n)
setd=lambda o,d:re.sub(r' d="[^"]*"',' d="%s"'%d,o)
getd=lambda o:re.search(r' d="([^"]*)"',o).group(1)
F1=[2,3,4,5,19,20,25,26,31,32,37,38,43]
for i in F1: sub('floor-%d'%i,lambda o:o.replace('rm-f-floor_field','rm-f-floor_built'))
# F002: court ring, from the point before the changed run to the one after it
C={17:'928,572 925,576 906,576 906,580 886,580 886,576 866,576 865,575',
35:'927,1472 925,1472 906,1472 906,1468 886,1468 886,1472 866,1472 865,1472',
23:'1345,797 1344,796 1344,777 1340,777 1340,758 1344,758 1344,740 1345,739',
29:'1345,1309 1344,1308 1344,1289 1340,1289 1340,1270 1344,1270 1344,1252 1345,1251',
41:'575,1052 576,1051 576,1034 580,1034 580,1014 576,1014 576,997 575,996'}
for i,t in C.items():
    run=P(t)
    def fn(o):
        parts=re.findall(r'M[^MZ]*Z',getd(o)); r=P(parts[0].replace('M','').replace('L','').replace('Z',''))
        a,b=r.index(run[0]),r.index(run[-1]); n=len(r); q=run
        if (b-a)%n>n/2: a,b=b,a; q=run[::-1]
        k=(b-a)%n; assert k==5,(i,k,[r[(a+j)%n] for j in range(k+1)])
        rot=r[a:]+r[:a]; return setd(o,' '.join([D(q+rot[k+1:])]+parts[1:]))
    sub('floor-%d'%i,fn)
T={18:'866,505 871,501 921,501 928,508 928,556 922,561 906,561 906,580 886,580 886,561 872,561 866,555',
24:'1363,744 1369,738 1414,738 1420,744 1420,792 1414,798 1369,798 1363,792 1363,777 1340,777 1340,758 1363,758',
30:'1363,1256 1369,1250 1414,1250 1420,1256 1420,1304 1414,1310 1369,1310 1363,1304 1363,1289 1340,1289 1340,1270 1363,1270',
36:'866,1542 871,1547 921,1547 928,1540 928,1493 922,1487 906,1487 906,1468 886,1468 886,1487 872,1487 866,1493',
42:'501,998 507,992 557,992 562,998 562,1014 580,1014 580,1034 562,1034 562,1050 557,1056 507,1056 501,1050'}
for i,t in T.items(): sub('floor-%d'%i,lambda o:setd(o,D(P(t))))
new=[]; n=max(int(x) for x in re.findall(r'id="(?:wall|ledge|floor)-(\d+)"',s))
for i,v in (('wall-t13253',(998,612)),('wall-t5b9f9',(1309,667)),('wall-t4078f',(1309,1381)),('wall-te2fd3',(998,1437))):
    o=el(i); p=P(getd(o).replace('M','').replace('L','')); k=p.index(v)
    a,b=p[:k+1],p[k:]
    if i=='wall-t5b9f9': a,b=b,a
    n+=1; new.append('wall-%d'%n)
    m=setd(o,D(a,False)); u=setd(o,D(b,False)).replace('id="%s"'%i,'id="wall-%d" data-unreached="1"'%n)
    s=s.replace(o,m+'\n'+u)
open(f,'w').write(s); print(new)
R=[{"id":"F001","reply":"fixed","text":"All 13 platforms have the laid floor, rm-f-floor_built. The strips of terrace behind them stay natural.","changed":['floor-%d'%i for i in F1]},
{"id":"F002","reply":"fixed","text":"At all five towers the laid floor now ends at the door. The court's natural floor goes on through the gap up to it and fills the two corners inside the curved wall. Where the data has no floor, it stays paper.","changed":['floor-%d'%i for i in [*C,*T]]},
{"id":"F003","reply":"fixed","text":"I know of no way up. Each of the four outer walls is split at the vault; the stretch from there to the tower is a line of its own with data-unreached. The rest of the wall keeps its id, and the ledges stay at full strength.","changed":['wall-t13253','wall-t5b9f9','wall-t4078f','wall-te2fd3']+new}]
json.dump(R,open('out/replies.json','w'),indent=1)
