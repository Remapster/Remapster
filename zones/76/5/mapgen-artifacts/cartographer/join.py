p='out/drawing.svg'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
r('L963,1180 L971,1180"/>','L963,1180"/>')
r('L1085,1180 L1077,1180"/>','L1085,1180"/>')
r('d="M971,1180 L1017,1180','d="M963,1180 L1017,1180')
r('L1031,1180 L1077,1180"/>','L1031,1180 L1085,1180"/>')
open(p,'w').write(s)
