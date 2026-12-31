# remark closed-banks and shrine-rock-spike: regroup the bank lines into walls and light landings, same points
import re
p='out/drawing.svg'; s=open(p).read()
def pts(i):
    m=re.search(r'<polyline id="%s"[^>]*points="([^"]*)"'%i,s); return m[1].split()
def cat(*ps):
    r=[]
    for q in ps:
        for a in q:
            if not r or r[-1]!=a: r.append(a)
    return r
def sub(l,a,b):
    i=l.index(a); j=l.index(b); return l[i:j+1]
P={i:pts('wall-%d'%i) for i in range(1,57)}
light={};wall={};gone=[]
w2,w5,w9,w39=P[2],P[5],P[9],P[39]
wall[1]=cat(P[1],sub(w2,'810,658','810,671')); light[2]=sub(w2,'810,671','800,678'); wall[3]=cat(['800,678','731,679'],P[3])
wall[4]=cat(P[4],sub(w5,'724,707','801,689')); light[5]=sub(w5,'801,689','821,673'); wall[6]=cat(['821,673'],P[6])
wall[7]=cat(P[7],P[8]); gone+=[8]
wall[8]=['842,1073','842,1087']; gone.remove(8)
i=w9.index('810,1138'); light[9]=sub(w9,'842,1087','811,1120')+['810,1132']
wall[11]=cat(['810,1132'],w9[i:],P[11],P[12]); gone+=[12]
wall[13]=cat(P[13],P[15]); gone+=[15]
wall[16]=cat(P[16],P[17]); gone+=[17]
wall[20]=cat(P[18],P[20],P[21]); gone+=[18,21]
wall[24]=cat(P[22],P[24]); gone+=[22]
wall[29]=cat(P[29],['1258,637','1258,640','1258,660']); light[30]=['1258,660','1258,711']
wall[33]=cat(P[31],P[33],P[34],P[35]); gone+=[31,34,35]
wall[36]=cat(P[36],P[37],P[38],['1279,934']); gone+=[37,38]
i=w39.index('1276,934'); light[39]=['1279,934']+w39[i:-1]+['1302,787']   # 1302,787 to 1302,760 is wall-75
wall[40]=cat(P[41],reversed(P[40])) ; gone+=[41]
wall[44]=cat(reversed(P[44]),['1269,635','1268,640','1268,662']); light[42]=['1268,662','1268,669']; NEW=['1268,669','1268,711']
wall[47]=cat(P[47],P[48]); gone+=[48]
wall[51]=cat(P[49],P[51]); gone+=[49]
for d,c,x in((wall,'rm-s-wall',''),(light,'rm-s-water_edge',' data-landing="1"')):
    for k,v in d.items():
        t='<polyline id="wall-%d" class="%s" data-layer="walls"%s points="%s"/>'%(k,c,x,' '.join(v))
        s,n=re.subn(r'<polyline id="wall-%d" [^>]*/>'%k,t,s); assert n==1,k
for k in gone: s,n=re.subn(r'<polyline id="wall-%d" [^>]*/>\n'%k,'',s); assert n==1,k
t=re.search(r'<polyline id="wall-42" [^>]*/>',s)[0]
s=s.replace(t,t+'\n<polyline id="wall-83" class="rm-s-wall" data-layer="walls" points="%s"/>'%' '.join(NEW))
s=s.replace('1409,1081 1414,1081 1424,1082"','1409,1081 1414,1081"')
s=s.replace('801,1112 810,1130"','801,1112 810,1132"').replace('L810 1130 L810 1131 L','L810 1132 L')
assert 'wall-83' in s
open(p,'w').write(s); print('gone',gone)
