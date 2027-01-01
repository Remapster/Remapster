import re
p='out/drawing.svg';s=open(p).read()
def rm(i):
    global s
    s,n=re.subn(rf'<path id="{i}" [^>]*/>\n','',s);assert n==1,i
def rep(i,a,b):
    global s
    m=re.search(rf'<path id="{i}" [^>]*/>',s);assert m and m[0].count(a)==1,(i,a)
    s=s.replace(m[0],m[0].replace(a,b))
s,n=re.subn(r'<g id="room-\d+" .*?</g>\n','',s,flags=re.S);print('rooms out',n)
s,n=re.subn(r'<g id="residential-way" .*?</g>\n','',s,flags=re.S);print(n)
for i in 'floor-15 floor-17 floor-21 floor-23 floor-32 wall-9 wall-14 wall-13 wall-18'.split(): rm(i)
# doors shut
rep('wall-t6e882','M563,1017 L608,1062 L685,1062','M540,1018 L553,1029 L563,1017 L608,1062 L795,1062')
rep('floor-12','L554,1026 L554,1030 L541,1018','L553,1029 L540,1018')
rep('floor-41','L554,1030','L553,1029')
rep('wall-t23f58','L682,999','L708,999')
rep('wall-t33279','L500,862','L500,878')
rep('wall-t75d5f','L525,782','L562,819 L562,821')
rep('wall-17','M270,769 L270,765 L291,765','M291,765 L270,765 L270,784 L291,784')
rep('wall-tccbd9','L773,781','L789,781')
rep('wall-t5c135','L845,807','L857,819')
rep('wall-t29534','L883,869','L883,885')
rep('wall-te7b0c','L1434,886','L1434,912')
rep('wall-tac717','L1434,961','L1434,972')
rep('wall-tba93c','M1663,946','M1663,962');rep('wall-tba93c','L1643,902','L1632,891')
rep('wall-5','L1626,1022','L1636,1012')
rep('wall-45','L1431,751','L1475,707')
# exits gone
rep('wall-tc0f54','L781,1263','L817,1261');rep('wall-tf5528',' L798,1280','')
rep('wall-tbc503','L1523,1263','L1487,1261');rep('wall-t455fb',' L1506,1280','')
rep('wall-t942c3','L1681,576','L1681,576 L1664,558')
rep('floor-27','L1139,912 L1165,912','L1139,935 L1165,935')
rep('wall-t6880b',' L1139,912','');rep('wall-tceb40',' L1165,912','')
m=re.search(r'<path id="wall-47" [^>]*/>\n',s)[0]
s=s.replace(m,m+re.sub(r'd="[^"]*"','d="M1139,935 L1165,935"',m).replace('wall-47','wall-48'))
open(p,'w').write(s)
