import re,random,sys
n=int(sys.argv[1]); random.seed(n); s=open('scratch/decor.r1-24.svg').read()
if n:
    s=re.sub(r'(id="thicket-m-2"[^>]* d=")([^"]*)',lambda m:m[1]+re.sub(r'(\d+),(\d+)',lambda q:'%d,%d'%(int(q[1])+3+random.randint(-4,4),int(q[2])+3+random.randint(-4,4)),m[2]),s)
open('out/decor.svg','w').write(s)
