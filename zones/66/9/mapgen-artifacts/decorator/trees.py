import re
p='out/decor.svg';t=open(p).read()
pos=[(918,895),(1153,897),(1139,963),(1023,974),(1086,1020),(955,1217)]
s=.9
for i,(x,y) in enumerate(pos,1):
    new='x="%.1f" y="%.1f" width="%.1f" height="%.1f"'%(x-16*s,y-54*s,32*s,56*s)
    t,n=re.subn(r'(<use id="tree-%d"[^>]*?) x="[^"]*" y="[^"]*" width="[^"]*" height="[^"]*"'%i,r'\1 '+new,t);assert n==1,i
open(p,'w').write(t)
