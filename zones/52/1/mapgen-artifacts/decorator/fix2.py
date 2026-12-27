p='scratch/labels.py';s=open(p).read()
for a,b in (("anchor=[880,925],leader=dict(points=[],shape='straight'","anchor=[880,929],leader=dict(points=[[-29,-29]],shape='elbow'"),("offset=[-202,-29]","offset=[-202,-31]"),("offset=[136,-96]","offset=[136,-99]")):
    assert a in s,a
    s=s.replace(a,b)
open(p,'w').write(s)
