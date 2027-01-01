# bays of the chambers (F001) and recesses at the sealed side gates (F002); east = mirror about x 1024
import re
P='out/drawing.svg'; s=open(P).read()
E=lambda l:[(2048-x,y) for x,y in l]; S=lambda l:[(x,2056-y) for x,y in l]
j=lambda l:' L'.join('%d,%d'%p for p in l)
def sub(pid,a,b):
    global s
    m=re.search(r'<path id="%s"[^>]* d="([^"]+)"'%pid,s); d=m[1]; a=j(a); b=j(b)
    assert d.count(a)==1,(pid,a,d)
    s=s[:m.start(1)]+d.replace(a,b)+s[m.end(1):]
def setd(pid,l):
    global s
    s,n=re.subn(r'(<path id="%s"[^>]* d=")[^"]+'%pid,lambda m:m[1]+'M'+j(l),s); assert n==1
def after(pid,new,l):
    global s
    m=re.search(r'<path id="%s"[^>]*/>\n'%pid,s)
    s=s[:m.end()]+'<path id="%s" class="rm-s-wall_built" data-layer="walls" d="M%s"/>\n'%(new,j(l))+s[m.end():]
# gates: wall run (a,b) -> recess between
G=[(('floor-1','floor-2'),('wall-ta5d2a','wall-tf9826'),[
    ([(614,646),(614,738)],[(614,646),(614,679),(603,679),(603,712),(614,712),(614,738)]),
    ([(606,746),(514,746)],[(606,746),(580,746),(580,735),(547,735),(547,746),(514,746)]),
    ([(514,798),(606,798)],[(514,798),(547,798),(547,809),(580,809),(580,798),(606,798)]),
    ([(614,806),(614,900)],[(614,806),(614,832),(603,832),(603,865),(614,865),(614,900)])]),
   (('floor-9','floor-10'),('wall-t47df3','wall-tec8e1'),[
    ([(666,1156),(666,1248)],[(666,1156),(666,1191),(677,1191),(677,1224),(666,1224),(666,1248)]),
    ([(676,1258),(768,1258)],[(676,1258),(701,1258),(701,1247),(734,1247),(734,1258),(768,1258)])])]
for fl,wl,runs in G:
    for k,f in enumerate((lambda l:l,E)):
        for a,b in runs:
            sub(wl[k],f(a),f(b))
            if fl[k] in('floor-1','floor-2'):   # the floor runs the other way round
                if a==[(614,646),(614,738)]:    # its closing side: last point is 614,738
                    m=re.search(r'(<path id="%s"[^>]* d="[^"]*?) Z"'%fl[k],s)
                    s=s[:m.end(1)]+' L'+j(f(b[::-1][1:-1]))+s[m.end(1):]
                else: sub(fl[k],f(a[::-1]),f(b[::-1]))
            else: sub(fl[k],f(a),f(b))
# chambers, north one; the south one is its mirror about y 1028
lo=[(656,1019),(676,1019),(676,998),(707,998),(707,980),(688,980),(688,964),(670,964)]
up=[(670,938),(688,938),(688,922),(704,922),(704,905),(730,905),(730,922),(746,922),(746,938),(763,938),(763,964),(746,964),(746,980),(726,980),(726,998),(758,998),(758,1019),(769,1019)]
n=13
for k,f in enumerate((lambda l:l,E)):
    for w,g in ((('wall-tc63cd','wall-t4074e')[k],f),(('wall-tc7e80','wall-t132e8')[k],lambda l,f=f:f(S(l)))):
        setd(w,g(up)); after(w,'wall-%d'%n,g(lo)); n+=1
    fl=('floor-7','floor-8')[k]
    setd(fl,f(lo+up)+f(S(lo+up))[::-1]); s=re.sub(r'(id="%s"[^>]* d="[^"]+)"'%fl,r'\1 Z"',s)
open(P,'w').write(s)
