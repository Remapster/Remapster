import re
p='out/decor.svg'; s=open(p).read(); dr=open('drawing.svg').read()
def once(pat):
    global s
    m=re.findall(pat,s); assert len(m)==1,(pat,len(m)); return m[0]
def rm(i):
    global s
    s=s.replace(once(r'<[a-z]+ id="%s"[^>]*/>\n?'%re.escape(i)),'')
def wall(i): return re.search(r'<path id="%s"[^>]* d="([^"]+)"'%i,dr)[1]
for i in ('tree-20','log-8','log-9','log-10','log-11','log-12','water.river-13','water.river-10','water.river-8','water.river-7'): rm(i)
for w,d in (('water.river-11','wall-11'),('water.river-9','wall-9')):
    old=once(r'<path id="%s"[^>]*/>'%re.escape(w))
    s=s.replace(old,re.sub(r' d="[^"]+"',' d="%s"'%wall(d),old))
A=[('forest','one-way-g6',916,830,-42,.5),('forest','one-way-i7',1152,959,-90,.4),('forest','one-way-j8',1264,976,0,.65),
('forest','one-way-i9',1092,1180,0,.5),('forest','one-way-j11-ledge',1250,1424,-90,.4),
('lakes','one-way-i8-stones',1203,1006,0,.4),('lakes','one-way-j10-stones',1222,1263,-50,.35),('lakes','one-way-j11-stones',1267,1452,0,.4)]
for g,i,x,y,a,k in A:
    u='<use id="%s" data-layer="decorations" height="%g" href="#rm-one-way" width="%g" x="%g" y="%g"%s/>\n'%(i,40*k,112*k,x-44*k,y-21*k,' transform="rotate(%g %g %g)"'%(a,x,y) if a else '')
    j=s.index('</g>',s.index('<g id="%s"'%g)); s=s[:j]+u+s[j:]
open(p,'w').write(s)
