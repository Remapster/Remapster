import re
p='out/drawing.svg'; t=open(p).read()
def sub(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
def attr(i,f):
    global t
    m=re.search(r'(<path id="%s"[^>]* d=")([^"]*)(")'%i,t); assert m,i
    n=f(m[2]); assert n!=m[2],i
    t=t[:m.start(2)]+n+t[m.end(2):]
for i in ('floor-11','floor-10','floor-26','floor-28','floor-29','floor-30'):
    t,n=re.subn(r'<path id="%s"[^>]*/>\n'%i,'',t); assert n==1,i
attr('floor-1',lambda d:d.replace('L973,1248 L1101,1248','L973,1248 L1024,1248 L1024,1259 L1049,1259 L1049,1248 L1101,1248').replace('L776,588 Z','L776,588 L776,579 L736,579 Z'))
attr('wall-t0a9bc',lambda d:d.replace('M736,588','M776,588 L776,579 L736,579 L736,588'))
attr('wall-tbe711',lambda d:d+' L1024,1259 L1049,1259 L1049,1248')
attr('wall-t255a6',lambda d:d+' L470,909')
attr('wall-t42fb9',lambda d:'M1478,1039 L1478,1062')
attr('wall-t42ea0',lambda d:'M1478,1062 L1478,1085')
open(p,'w').write(t)
