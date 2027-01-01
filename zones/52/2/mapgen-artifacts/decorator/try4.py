import re,random,sys
n=int(sys.argv[1]); random.seed(n); s=open('scratch/decor.base.svg').read()
if n:
    s=re.sub(r'(id="thicket-m-17"[^>]* d=")([^"]*)',lambda m:m[1]+re.sub(r'(\d+),(\d+)',lambda q:'%d,%d'%(int(q[1])+random.randint(-3,3),int(q[2])+random.randint(-3,3)),m[2]),s)
open('out/decor.svg','w').write(s)
