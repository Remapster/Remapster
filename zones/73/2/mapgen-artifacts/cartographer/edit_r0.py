import re
p='out/drawing.svg'; s=open(p).read()
W='<path id="%s" class="rm-s-wall_built" data-layer="walls" %sd="%s"/>'
n=17
for wid,dx,first,last in [('wall-t4abaa',0,'M957,908 L957,957 L835,957 L835,836 L843,836','M949,836 L957,836 L957,884'),
                          ('wall-t73642',256,'M1140,957 L1091,957 L1091,836 L1099,836','M1205,836 L1213,836 L1213,957 L1164,957')]:
    f=lambda x,y:f'{x+dx},{y}'
    pale=f'M{f(843,836)} L{f(843,811)} L{f(833,801)} A87,87 0 0 1 {f(959,801)} L{f(949,811)} L{f(949,836)}'
    new='\n'.join([W%(wid,'',first),W%(f'wall-{n}','',last),W%(f'wall-{n+1}','data-unreached="1" ',pale)]); n+=2
    s,c=re.subn(r'<path id="%s"[^>]*/>'%wid,lambda m:new,s); assert c==1
# doorway ends: 4 px from the centre before, 5 px now
def setd(i,d):
    global s
    s,c=re.subn(r'(<path id="%s" [^>]* d=")[^"]*'%i,lambda m:m[1]+d,s); assert c==1,i
rot=lambda q,k:q if k==0 else rot((2048-q[1],q[0]),k-1)
D=lambda l,k:'M'+' L'.join('%d,%d'%rot(q,k) for q in l)
for k in range(4):
    for m,l in enumerate([[(992,884),(992,891)],[(992,901),(992,908)],[(1012,928),(1019,928)],[(1029,928),(1036,928)]]):
        setd(f'wall-{4*k+m+1}',D(l,k))
for k,i in enumerate(['wall-tbe64c','wall-t9263b','wall-t6a3b3','wall-tea7b8']):
    setd(i,D([(1019,993),(993,993),(993,1019)],k))
open(p,'w').write(s)
