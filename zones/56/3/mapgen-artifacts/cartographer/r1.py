import json
p='out/drawing.svg'; s=open(p,encoding='utf-8',newline='').read()
def after(anchor,new):
    global s
    i=s.index('<path id="%s"'%anchor); j=s.index('\n',i)+1
    s=s[:j]+new+s[j:]
def L(i,d):
    assert 'id="%s"'%i not in s
    return '<path id="%s" class="rm-s-wall" data-layer="walls" d="%s"/>\n'%(i,d)
after('ledge-t0efb5', L('ledge-41','M785,1043 L789,1043 L796,1046 L806,1047 L813,1050')+L('ledge-42','M1007,1008 L1004,1005 L998,1002 L988,1002 L984,1000 L979,997'))
after('ledge-25', L('ledge-43','M1041,979 L1044,979 L1051,982 L1060,985')+L('ledge-44','M1235,913 L1235,916 L1237,920 L1238,928 L1239,936 L1242,941'))
for f in ('floor-15','floor-14'):
    a='id="%s" class="rm-f-floor_field" data-layer="context" '%f
    assert s.count(a)==1; s=s.replace(a,a+'data-covered="yes" ')
open(p,'w',encoding='utf-8',newline='').write(s)
