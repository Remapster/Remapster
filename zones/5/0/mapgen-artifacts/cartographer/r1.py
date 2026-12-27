import re
p='out/drawing.svg'
s=open(p).read()
def el(i): return re.search(rf'[ \t]*<path id="{re.escape(i)}"[^>]*/>\n?',s).group(0)
def pts(i): return re.findall(r'-?\d+,-?\d+',re.search(r' d="([^"]*)"',el(i)).group(1))
def setp(i,q):
    global s
    e=el(i); s=s.replace(e,re.sub(r' d="[^"]*"',' d="M'+' L'.join(q)+'"',e))
def rm(i):
    global s; s=s.replace(el(i),'')
# F001: one ledge round each blind end
for a,extra in (('ledge-tb337d',['880,718','879,723']),('ledge-ta6d48',['1327,1363','1328,1358'])):
    A,B=pts(a),pts(a+'.1'); print(a,A[-2:],B[:2]); setp(a,A+extra+B); rm(a+'.1')
# F002
setp('wall-50',['1345,716']+pts('wall-50')); setp('wall-51',pts('wall-51')+['1334,724','1345,724'])
# F006
setp('wall-122',['867,1100']+pts('wall-122')); setp('wall-121',pts('wall-121')+['867,1108'])
n=max(int(x) for x in re.findall(r'id="wall-(\d+)"',s))
e=el('floor-38')
new=''.join(f'<path id="wall-{n+k}" class="rm-s-trail" data-layer="walls" data-unreached="1" d="{d}"/>\n' for k,d in ((1,'M876,1099 L876,1080'),(2,'M884,1103 L884,1080')))
s=s.replace(e,e+new)
# F004: the same change on the walls and on the floor along them
for old,nw in ((['1514,989','1516,984','1519,984','1518,977','1502,964','1513,964'],['1514,989','1516,984','1512,975','1510,968','1513,964']),
 (['1303,1388','1313,1379','1313,1386'],['1303,1388','1313,1386'])):
    for o,w in ((old,nw),(old[::-1],nw[::-1])):
        c=s.count(' L'.join(o)); print(o[0],c); s=s.replace(' L'.join(o),' L'.join(w))
print('833',s.count(' L833,1411')); s=s.replace(' L833,1411','')
open(p,'w').write(s)
