import re,sys
n0,s0,step=map(int,sys.argv[1:])
s=open('scratch/grouped.svg').read()
s=re.sub(r'<g id="flight-[^"]*">\n((?:<path[^>]*/>\s*)+)</g>\n',lambda m:m[1],s)
for n,b in (('mid-n',n0),('mid-s',s0)):
    for i in range(5):
        y=b+i*step
        s,c=re.subn(r'(id="stair-%s-%d"[^>]* d=")[^"]*'%(n,i+1),r'\g<1>M1050,%d L1062,%d'%(y,y),s); assert c==1
open('out/decor.svg','w').write(s)
