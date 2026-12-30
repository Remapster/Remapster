import re
p='out/decor.svg';t=open(p).read()
for k,dx,dy in(('tree.3',2,-4),('tree.5',4,4),('tree.6',-5,5),('tree.34',-4,-2),('tree.14',38,-35)):
    def f(m):
        s=re.sub(r' x="([\d.]+)"',lambda q:' x="%.1f"'%(float(q[1])+dx),m[0]); s=re.sub(r' y="([\d.]+)"',lambda q:' y="%.1f"'%(float(q[1])+dy),s)
        return re.sub(r'translate\((\d+)',lambda q:'translate(%d'%(int(q[1])+2*dx),s)
    t,n=re.subn(r'<use id="%s" [^>]*>'%re.escape(k),f,t);assert n==1
open(p,'w').write(t)
