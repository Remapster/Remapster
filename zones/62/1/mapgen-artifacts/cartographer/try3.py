import re,sys
v,W=sys.argv[1],int(sys.argv[2])
t=open('scratch/base.svg').read()
def sub(a,b):
    global t
    assert t.count(a)==1,(a,t.count(a)); t=t.replace(a,b)
yN,yS=(860,875) if W==1235 else (861,876)
tail=f'L1244,856 L{W},{yN} L{W},{yS} L1238,873 L1245,872'
if v=='far':
    sub('L1265,849 L1257,855 L1245,856 L1245,872 L1257,871 L1270,864','L1265,849 L1270,864')
    sub('L1265,849 L1257,855 L1247,856"','L1265,849"'); sub('M1247,872 L1257,871 L1270,864','M1270,864')
    d=f'M1265,849 L1257,855 {tail} L1257,871 L1270,864 Z'
else:
    sub('L1257,855 L1245,856 L1245,872 L1257,871','L1257,855 L1257,871')
    sub('L1257,855 L1247,856"','L1257,855"'); sub('M1247,872 L1257,871','M1257,871')
    d=f'M1257,855 {tail} L1257,871 Z'
t,k=re.subn(r'(id="floor-15"[^>]*? d=")[^"]*',lambda m:m[1]+d,t); assert k==1
open('out/drawing.svg','w').write(t)
