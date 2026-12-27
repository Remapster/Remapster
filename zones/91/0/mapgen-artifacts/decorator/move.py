import re,json
p='out/decor.svg';t=open(p).read()
for k,dx,dy in(('tree.16',2,-10),('tree.25',-15,15),('tree.32',2,-3),('tree.30',-3,1)):
    def f(m):
        s=re.sub(r' x="([\d.]+)"',lambda q:' x="%.1f"'%(float(q[1])+dx),m[0]); s=re.sub(r' y="([\d.]+)"',lambda q:' y="%.1f"'%(float(q[1])+dy),s)
        return re.sub(r'translate\((\d+)',lambda q:'translate(%d'%(int(q[1])+2*dx),s)
    t,n=re.subn(r'<use id="%s" [^>]*>'%re.escape(k),f,t);assert n==1
open(p,'w').write(t)
d=json.load(open('out/labels.json'));L={l['id']:l for l in d['labels']}
L['water.promises']['leader']['points']=[[-141,-148]]
a=L['water.partings'];a['label']['offset']=[290-543,1247-1385];a['leader']['points']=[[-128,-138]]
a['note']+='; 14 px further south than there, so that the grid line at y 1216 does not run through it (N-05)'
json.dump(d,open('out/labels.json','w'),indent=1,ensure_ascii=False)
