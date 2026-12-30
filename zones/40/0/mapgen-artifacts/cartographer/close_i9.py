import re
p='out/drawing.svg'; s=open(p).read()
def sub(i,f):
    global s
    m=re.search(r'(<path id="%s"[^>]* d=")([^"]*)(")'%i,s); assert m,i
    s=s[:m.start(2)]+f(m.group(2))+s[m.end(2):]
NEW='L1131,1102 L1138,1103 L1144,1104 L1157,1104 L1162,1105'
def fl(d):
    a=d.index('L1131,1102 L1133,1106'); e='L1158,1108 L1162,1105'; b=d.index(e,a)
    return d[:a]+NEW+d[b+len(e):]
sub('floor-1',fl)
sub('wall-tb7e8e',lambda d:d[:d.index('L1131,1102')]+NEW)
def te(d):
    assert d.startswith('M1158,1108 L1162,1105 '); return 'M'+d[len('M1158,1108 L'):]
sub('wall-te83aa',te)
s,n=re.subn(r'[ \t]*<path id="wall-tdef4f"[^>]*/>\n','',s); assert n==1
open(p,'w').write(s)
