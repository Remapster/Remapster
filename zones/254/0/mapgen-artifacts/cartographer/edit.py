import re
f='out/drawing.svg'; s=open(f).read()
gone='floor-10 floor-11 floor-12 floor-20 floor-21 floor-22 floor-23 floor-24 floor-25 floor-26 floor-27 floor-30 wall-tf5e43 wall-t7f63c wall-tc433c wall-t03ef6 wall-tc3530 wall-t3af33 wall-t4a85d wall-t40738 wall-t960c3 wall-t7e819 wall-961 wall-962 wall-960 wall-t5e2ea wall-t89a62 wall-tf8954 wall-tb7e96 wall-t15d13 wall-28 wall-t370bc wall-t56c8e wall-t1f043 wall-t8f121 wall-t7f6e5 wall-td5ec8'.split()
for i in gone:
    s,n=re.subn(rf'<path id="{i}"[^>]*/>\n','',s); assert n==1,i
def d(i,fn):
    global s
    m=re.search(rf'(id="{i}"[^>]*? d=")([^"]*)"',s); s=s[:m.start(2)]+fn(m[2])+s[m.end(2):]
def between(t,a,b,new):  # replace what lies between points a and b
    i=t.index(a); j=t.index(b,i); return t[:i+len(a)]+' '+new+(' ' if new else '')+t[j-1:]
def floor(t):
    subs=[p.strip()+' Z' for p in t.split('Z') if p.strip()]
    subs=[p for p in subs if not p.startswith(('M652,1568','M1174,1061'))]
    k=next(i for i,p in enumerate(subs) if p.startswith('M350,1862')); o=subs[k]
    o=between(o,'1540,565','1514,568','L1531,567 L1522,565')
    o=between(o,'1268,534','1240,537','L1262,533 L1254,535 L1245,534')
    o=between(o,'880,1275','863,1272','L872,1272')
    a=o.index('438,1769'); b=o.index('440,1756')+8
    subs[k]='M'+o[a:b]+' L436,1761 Z'
    return ' '.join(subs)
d('floor-1',floor)
d('wall-t70ea3',lambda t:t[:t.index('1240,537')+8]+' L1245,534 L1254,535 L1262,533 L1268,534')
d('wall-t29125',lambda t:'M'+t[t.index('1268,534'):t.index('1514,568')+8]+' L1522,565 L1531,567 L1540,565')
d('wall-10',lambda t:'M'+t[t.index('1540,565'):])
d('wall-taa448',lambda t:t[:t.index('440,1756')+8]+' L436,1761 L438,1769')
d('wall-tbdaf7',lambda t:'M'+t[t.index('438,1769'):])
d('wall-964',lambda t:'M880,1275 L872,1272 L'+t[t.index('863,1272'):])
open(f,'w').write(s)
