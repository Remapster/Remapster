import re,subprocess
p='out/drawing.svg'; s=open(p).read()
def d(i,old,new):
    global s
    m=re.search(r'(<path id="%s"[^>]* d=")([^"]+)'%i,s); assert m and m[2].count(old)==1,(i,old)
    s=s[:m.start(2)]+m[2].replace(old,new)+s[m.end(2):]
def rm(i):
    global s
    s,n=re.subn(r'<path id="%s"[^>]*/>\n'%i,'',s); assert n==1,i
def rmg(g):
    global s
    s,n=re.subn(r'<g id="%s"[^>]*>\n</g>\n'%g,'',s); assert n==1,g
# floor ends on the closing walls
d('floor-1','M680,1362 L688,1366 L698,1364','M698,1364')
d('floor-1','L694,1351 L684,1357 L680,1357','L694,1351 L698,1355 L694,1360')
d('floor-1','L1063,1418 L1069,1430 L1075,1430 L1078,1424','L1063,1418 L1068,1416 L1072,1421 L1078,1424')
d('floor-1','L822,811 L822,819','L822,811 L819,814 L822,819')
for i in 'floor-5 wall-1 wall-4 wall-21 wall-22 floor-6 wall-2 wall-3 wall-24 wall-25 floor-2 wall-36 wall-37 floor-7 floor-8 wall-28 wall-29'.split(): rm(i)
# Fei'Yin: hall gone; the snow behind has one plain outline
d('floor-9','L1257,586 L1257,532 L1240,532 L1240,586 Z','Z')
# towers: covered way ends at the grille
def tower(ids,old,new):
    global s
    for i in ids:
        m=re.search(r'(<path id="%s"[^>]* d=")([^"]+)'%i,s); v=m[2]; assert re.search(old,v),i
        s=s[:m.start(2)]+re.sub(old,new,v)+s[m.end(2):]
tower(['floor-12','wall-8','wall-9','wall-30'],r',895\b',',897')
tower(['floor-15','wall-10','wall-11','wall-31'],r',895\b',',897')
tower(['floor-18','wall-12','wall-13','wall-32'],r',1055\b',',1057')
tower(['floor-21','wall-14','wall-15','wall-33'],r'(?<!\d)863,','865,')
tower(['floor-24','wall-16','wall-17','wall-34'],r'(?<!\d)1215,','1217,')
tower(['floor-27','wall-18','wall-19','wall-35'],r',1313\b',',1311')
open(p,'w').write(s)
