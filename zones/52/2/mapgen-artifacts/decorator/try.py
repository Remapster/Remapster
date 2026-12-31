import re,random,sys
random.seed(int(sys.argv[1])); s=open('scratch/decor.before-nudge.svg').read()
def j(k,s,r,dx=0,dy=0):
    return re.sub(r'(id="%s"[^>]* d=")([^"]*)'%k,lambda m:m[1]+re.sub(r'(\d+),(\d+)',lambda q:'%d,%d'%(int(q[1])+dx+random.randint(-r,r),int(q[2])+dy+random.randint(-r,r)),m[2]),s)
if sys.argv[1]!='0':
    s=j('thicket-m-1',s,3); s=j('thicket-m-2',s,3,2,3); s=j('thicket-m-17',s,3,0,-6)
open('out/decor.svg','w').write(s)
