import re
p='out/drawing.svg'; s=open(p).read()
def d(i,a,b):
    global s
    m=re.search(r'<path id="%s"[^>]*?/>'%re.escape(i),s); assert m,i
    o=m.group(0); assert o.count(a)==1,(i,a,o.count(a))
    s=s[:m.start()]+o.replace(a,b)+s[m.end():]
def after(i,new):
    global s
    m=re.search(r'<path id="%s"[^>]*?/>'%re.escape(i),s); assert m,i
    s=s[:m.end()]+'\n'+new+s[m.end():]
def W(i,pts,x=''): return f'<path id="{i}" data-layer="walls" class="rm-s-wall_built"{x} d="{pts}"/>'
# rooms the event does not have
s,n=re.subn(r'<g id="room-\d+".*?</g>\n','',s,flags=re.S); assert n==16,n
# doors walled up: the street wall runs on
d('wall-17','M270,769 L270,765','M270,780 L270,765')
d('wall-t75d5f','L525,782"','L525,782 L536,793"')
d('wall-t33279','L500,862"','L500,878"')
d('wall-t6e882','L685,1062"','L697,1062"')
d('wall-9','L747,1062"','L763,1062"')
d('wall-t23f58','L682,999"','L708,999"')
d('wall-tccbd9','L773,781"','L789,781"')
d('wall-t5c135','L845,807"','L857,819"')
d('wall-t29534','L883,869"','L883,885"')
d('wall-te7b0c','L1434,886"','L1434,912"')
d('wall-tac717','L1434,961"','L1434,972"')
d('wall-t942c3','M1632,891 ','M1643,902 L1632,891 ')
d('wall-t1370b','L1663,962"','L1663,946"')
d('wall-5','L1626,1022"','L1636,1012"')
# tavern front
after('wall-te7b0c',W('wall-45','M1424,759 L1475,707'))
# Tanners' Guild: the stairwell from the street stays, its back wall is closed
d('floor-12','L554,1026 L554,1030 L541,1018','L546,1034 L535,1023')
d('floor-41','L554,1030','L550,1026')
after('wall-tdca9e',W('wall-46','M563,1017 L546,1034 L535,1023'))
# gone exits
U=' data-unreached="1"'
d('wall-tc0f54',' L781,1263','' ); after('wall-tc0f54',W('wall-47','M800,1244 L817,1261')+'\n'+W('wall-48','M800,1244 L781,1263',U)+'\n'+W('wall-49','M817,1261 L798,1280',U))
d('wall-tf5528',' L798,1280','')
d('wall-tbc503',' L1523,1263',''); after('wall-tbc503',W('wall-50','M1504,1244 L1487,1261')+'\n'+W('wall-51','M1504,1244 L1523,1263',U)+'\n'+W('wall-52','M1487,1261 L1506,1280',U))
d('wall-t455fb',' L1506,1280','')
d('wall-t6880b',' L1139,912',''); d('wall-tceb40',' L1165,912','')
after('wall-t6880b',W('wall-53','M1139,928 L1165,928')+'\n'+W('wall-54','M1139,928 L1139,912',U)+'\n'+W('wall-55','M1165,928 L1165,912',U))
for f in ('floor-17','floor-23','floor-32'): d(f,'data-layer="context"','data-layer="context"'+U)
s,n=re.subn(r'<g id="residential-way".*?</g>\n','',s,flags=re.S); assert n==1
d('wall-t223bb','M1664,558 ','M1681,576 L1664,558 ')
open(p,'w').write(s)
