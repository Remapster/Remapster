import re
p='out/decor.svg'; s=open(p).read()
for k,x,y,f in(('north',1104,776,1.15),('east',1214,886,1.0)):
  pts=[(-3,-11),(6,-10),(11,-2),(8,7),(1,11),(-8,8),(-11,-1)]
  if k=='east':pts=[(-a,b) for a,b in pts]
  P=[(round(x+a*f),round(y+b*f)) for a,b in pts]; n=len(P)
  m=[((P[i][0]+P[(i+1)%n][0])/2,(P[i][1]+P[(i+1)%n][1])/2) for i in range(n)]
  d='M%g,%g'%m[-1]+''.join(' Q%d,%d %g,%g'%(*P[i],*m[i]) for i in range(n))+' Z'
  s,c=re.subn(r'(id="ice-column\.%s"[^>]* d=")[^"]*'%k,lambda q:q[1]+d,s); assert c==1
s=s.replace('x="1197.4"','x="1198.4"').replace('rotate(90 1226 922)','rotate(90 1227 922)')
open(p,'w').write(s)
