import math,re
# r1: treads between the new circles of the drawing (shaft 19 px, outer wall 53 px round 1024,1024)
cx=cy=1024; N=40; out=[]
for k in range(N):
    a=math.radians(360/N*(k+.5)); c,s=math.cos(a),math.sin(a)
    r1=min(53, 51/c) if c>0 else 53      # stop at the mouth of the passage, x 1075
    out.append("M%d,%d L%d,%d"%(round(cx+19*c),round(cy+19*s),round(cx+r1*c),round(cy+r1*s)))
p="out/decor.svg"; t=open(p).read()
t,n=re.subn(r'(id="stairs-spiral"[^>]* d=")[^"]+',lambda m:m.group(1)+" ".join(out),t); assert n==1
open(p,"w").write(t)
