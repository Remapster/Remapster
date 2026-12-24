p='scratch/build.py'; s=open(p).read()
a="json.dump({'units'"
s=s.replace(a,"next(l for l in R if l['id']=='shop.goldsmith')['leader']['attach']='top'\n"+a)
open(p,'w').write(s)
