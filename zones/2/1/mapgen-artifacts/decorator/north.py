import re
W=[(982,582),(983,564),(974,546),(972,534),(964,524),(952,519),(942,502),(928,492),(916,476)]
E=[(1136,608),(1129,592),(1112,589),(1104,582),(1096,560),(1076,550),(1069,532),(1045,522),(1036,500),(1014,488),(1006,468)]
def curve(P):
    d='M%d,%d'%P[0]; s=[P[0]]; c=P[0]
    for i in range(1,len(P)-1):
        a,b=P[i],P[i+1]; q=b if i==len(P)-2 else (round((a[0]+b[0])/2),round((a[1]+b[1])/2))
        d+=' Q%d,%d %d,%d'%(*a,*q)
        for t in(.25,.5,.75,1): s.append(tuple(round((1-t)**2*c[k]+2*t*(1-t)*a[k]+t*t*q[k]) for k in(0,1)))
        c=q
    return d,s
dw,sw=curve(W); de,se=curve(E)
c=eval(open('scratch/close.txt').read())
c[0]=[(1008,608),(1005,600),(984,594)]+sw+se[::-1]
open('scratch/close.txt','w').write(repr(c))
p='out/decor.svg';t=open(p).read()
for i,d in(('north-west',dw),('north-east',de)):
    t=re.sub(r'<path id="shore.%s"[^>]*>'%i,'<path id="shore.%s" data-layer="water" %sclass="rm-s-building" d="%s"/>'%(i,'data-unreached="1" ' if 'west' in i else '',d),t)
open(p,'w').write(t)
