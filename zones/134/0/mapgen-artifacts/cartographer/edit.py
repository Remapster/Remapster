import re
p='out/drawing.svg'; s=open(p).read()
def d(i,new=None,old=None):
    """replace the whole d of i, or one part of it that must be there once"""
    global s
    m=re.search(r'(<path id="%s"[^>]* d=")([^"]+)(")'%i,s); assert m,i
    v=m[2]
    if old: assert v.count(old)==1,(i,old,v.count(old)); v=v.replace(old,new)
    else: v=new
    s=s[:m.start(2)]+v+s[m.end(2):]
def rm(i):
    global s
    s,n=re.subn(r'<path id="%s"[^>]*/>\n'%i,'',s); assert n==1,i
def add(g,i,layer,cls,path,pale=False):
    global s
    m=re.search(r'<g id="%s"[^>]*>.*?(?=</g>)'%g,s,re.S); assert m,g
    e='<path id="%s" data-layer="%s" class="%s"%s d="%s"/>\n'%(i,layer,cls,' data-unreached="1"' if pale else '',path)
    s=s[:m.end()]+e+s[m.end():]
W,T,B='rm-s-wall','rm-s-trail','rm-s-wall_built'
# west: rocks at 694-698, tunnel ground ends at 652
d('wall-t502a7','M698,1364 L710,1366','M680,1362 L688,1366 L698,1364 L710,1366')
d('wall-t3b565','L694,1351','L694,1351 L684,1357 L680,1357')
g='way-ranguemont'; rm('floor-3')
top='L663,1356 L659,1354 L653,1355'; bot='L652,1360 L656,1362 L665,1364 L680,1362'
d('floor-5','M680,1357 %s %s Z'%(top,bot))
d('wall-1','M680,1362 L665,1364 L656,1362 L652,1360 L653,1355'); d('wall-4','M680,1357 L663,1356 L659,1354 L653,1355')
s=re.sub(r'(<path id="wall-[1234]" [^>]*?class="rm-s-trail")',r'\1 data-unreached="1"',s)
add(g,'wall-20','walls',W,'M694,1351 L698,1355 L694,1360 L698,1364')
add(g,'wall-21','walls',W,'M680,1362 L688,1366 L698,1364',1)
add(g,'wall-22','walls',W,'M694,1351 L684,1357 L680,1357',1)
# south: rocks at 1418-1421, tunnel ground ends at 1459
d('wall-t76103','L1063,1418','L1063,1418 L1069,1430')
d('wall-t33d4b','M1078,1424 L1076,1414','M1075,1430 L1078,1424 L1076,1414')
g='way-batallia'; rm('floor-4')
d('floor-6','M1069,1430 L1067,1447 L1066,1453 L1067,1459 L1073,1459 L1075,1452 L1075,1430 Z')
d('wall-2','M1069,1430 L1067,1447 L1066,1453 L1067,1459 L1073,1459'); d('wall-3','M1073,1459 L1075,1452 L1075,1430')
add(g,'wall-23','walls',W,'M1063,1418 L1068,1416 L1072,1421 L1078,1424')
add(g,'wall-24','walls',W,'M1063,1418 L1069,1430',1)
add(g,'wall-25','walls',W,'M1078,1424 L1075,1430',1)
# Xarcabard: rockfall
add('way-xarcabard','wall-26','walls',W,'M822,811 L819,814 L822,819')
# Fei'Yin: the fallen gate
d('wall-tc509c','M1170,586 L1240,586'); d('wall-tb7650','M1317,586 L1257,586')
g='feiyin-gate'
add(g,'wall-27','walls',B,'M1240,586 L1257,586')
add(g,'wall-28','walls',B,'M1240,586 L1240,532',1); add(g,'wall-29','walls',B,'M1257,586 L1257,532',1)
# towers: a grille across each stairway
for k,(t,q) in enumerate([('northwest','M749,895 L755,895'),('north','M1101,895 L1107,895'),('middle','M1005,1055 L1011,1055'),('southwest','M863,1197 L863,1203'),('east','M1215,1037 L1215,1043'),('south','M1069,1313 L1075,1313')]):
    add('tower-'+t,'wall-%d'%(30+k),'walls',T,q)
x='way-xarcabard'
add(x,'wall-36','walls',W,'M822,811 L811,806 L809,798 L803,791 L795,790 L790,784 L776,781 L774,778 L760,778 L754,781 L748,781 L737,778 L730,778 L727,780 L720,778 L713,783 L707,778',1)
add(x,'wall-37','walls',W,'M822,819 L810,816 L805,810 L797,809 L791,802 L789,794 L781,793 L777,790 L765,790 L759,784 L752,790 L745,788 L742,790 L724,787 L718,787 L712,790 L706,790',1)
# try pale on the unreached floor past the exits
s=re.sub(r'(<path id="floor-[28]" data-layer="context" class="[^"]+")',r'\1 data-unreached="1"',s)
open(p,'w').write(s)
