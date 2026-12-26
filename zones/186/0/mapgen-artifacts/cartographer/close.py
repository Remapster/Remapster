import re
p='out/drawing.svg'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
def rm(i):
    global s
    s,n=re.subn(r'<path id="%s" [^>]*/>\n'%i,'',s); assert n==1,i
r('L776,588 Z"/>\n<path id="wall-t0a9bc"','L776,588 L776,578 L736,578 Z"/>\n<path id="wall-t0a9bc"')
r('d="M736,588 L714,588 L705,594 L702,606 L702,640 L709,640 L709,678 L742,678 L742,794"','d="M776,588 L776,578 L736,578 L736,588 L714,588 L705,594 L702,606 L702,640 L709,640 L709,678 L742,678 L742,794"')
r('L973,1248 L1101,1248','L973,1248 L1024,1248 L1024,1258 L1049,1258 L1049,1248 L1101,1248')
r('d="M1049,1248 L1101,1248','d="M1024,1248 L1024,1258 L1049,1258 L1049,1248 L1101,1248')
r('L470,894 L470,909 L476,911','L470,894 L468,901 L470,909 L476,911')
r('L476,892 L470,894"','L476,892 L470,894 L468,901 L470,909"')
r('L1478,998 L1478,1039"','L1478,998 L1478,1085"')
for i in 'floor-10 floor-11 floor-26 floor-28 floor-29 floor-30 wall-t42fb9 wall-t42ea0'.split(): rm(i)
open(p,'w').write(s)
