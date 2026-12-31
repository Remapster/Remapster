import re,sys
X,W=int(sys.argv[1]),int(sys.argv[2])
t=open('scratch/base.svg').read()
def sub(a,b):
    global t
    assert t.count(a)==1,(a,t.count(a)); t=t.replace(a,b)
n,s=(855,871) if X==1257 else (856,872)
mid='' if X==1257 else f'L{X},{n} L{X},{s} '
sub('L1257,855 L1245,856 L1245,872 L1257,871 ','L1257,855 '+mid+'L1257,871 ')
end='' if X==1257 else f' L{X},{n}'
sub('L1257,855 L1247,856"','L1257,855'+end+'"')
st='M1257,871' if X==1257 else f'M{X},{s} L1257,871'
sub('M1247,872 L1257,871',st)
d=f'M{X},{n} L1244,856 L{W},860 L{W},875 L1238,873 L1245,872 L{X},{s} Z'
t,k=re.subn(r'(id="floor-15"[^>]*? d=")[^"]*',lambda m:m[1]+d,t); assert k==1
open('out/drawing.svg','w').write(t)
