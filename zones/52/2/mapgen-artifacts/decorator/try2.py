import re,random,sys
n=int(sys.argv[1]); random.seed(n); s=open('scratch/decor.r1-base.svg').read()
if n:
    r=lambda:random.randint(-3,3)
    P=[(1116,1020),(1128,1016),(1146,1017),(1150,1030),(1136,1044),(1119,1041)]
    d='M'+' L'.join('%d,%d'%(max(1114,x+r()),y+r()) for x,y in P)+' Z'
    s=re.sub(r'(id="thicket-m-5"[^>]* d=")[^"]*',lambda m:m[1]+d,s)
open('out/decor.svg','w').write(s)
