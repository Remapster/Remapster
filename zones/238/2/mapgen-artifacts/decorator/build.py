import re,math
D=open('drawing.svg').read()
def pts(i):
    d=re.search(r'id="%s" [^>]* d="([^"]+)"'%re.escape(i),D).group(1)
    return [tuple(map(int,p.split(','))) for p in re.findall(r'\d+,\d+',d)]
def P(ps,close=True): return 'M'+' L'.join('%d,%d'%p for p in ps)+(' Z' if close else '')
quay=[(960,979),(973,992),(1040,992),(1059,998),(1074,1008),(1085,1030),(1088,1046)]
lake=pts('wall-t78026')+quay+pts('wall-t6eb35')[::-1]+pts('wall-tb6fdf')[1:]+pts('wall-t7b572.3')[1:]+pts('wall-t7dcca')
L=[p for i,p in enumerate(lake) if i==0 or p!=lake[i-1]]
if L[0]==L[-1]: L.pop()
T=[(-38,21),(-48,15),(-53,6),(-53,-6),(-48,-15),(-38,-21),(-7,-21),(-7,-35),(7,-35),(7,-21),(38,-21),(48,-15),(53,-6),(53,6),(48,15),(38,21)]
def house(cx,cy,th):
    a=math.radians(th);c,s=math.cos(a),math.sin(a)
    return [(round(cx+x*c-y*s),round(cy+x*s+y*c)) for x,y in T]
def gold(i,d): return f'<path id="{i}" data-layer="landmarks" class="rm-f-building rm-s-building" d="{d}"/>'
def line(i,d): return f'<path id="{i}" data-layer="landmarks" class="rm-s-building" d="{d}"/>'
def hut(i,x,y,y2): return gold(i,f'M{x},{y+24} A24,24 0 0 1 {x+48},{y+24} V{y2-24} A24,24 0 0 1 {x},{y2-24} Z')
hn=house(590,658,225); hw=house(492,828,135); hse=house(518,1291,-55); hs=house(448,1467,0)
print('hn',hn);print('hw',hw);print('hse',hse);print('hs',hs)
exec(open('scratch/snap.py').read())
sw=[(374,1197),(384,1188),(397,1184),(402,1183),(410,1190),(417,1201),(417,1231),(431,1231),(431,1245),(417,1245),(417,1276),(410,1286),(401,1291),(389,1291),(380,1286),(374,1273),(373,1253),(370,1235),(370,1210)]
G={}
G['grove-north']=[gold('house.north',P(hn)),gold('house.west',P(hw)),
 gold('house.two-storey',P([(576,806),(580,796),(586,788),(594,784),(602,787),(611,789),(618,796),(622,806),(622,814),(635,814),(635,857),(622,857),(622,870),(618,881),(610,889),(599,892),(588,889),(580,881),(576,870)])),
 line('house.two-storey.landing','M622,806 V870 M622,819 H610 V857 H622 M610,838 H635'),
 '<path id="stairs.deck" data-layer="stairs" class="rm-s-stair" d="M630,861 H640 M630,865 H640"/>']
G['grove-south']=[gold('house.south-west',P(sw)),gold('house.south-east',P(hse)),gold('house.south',P(hs))]
G['huts']=[hut('hut.west',846,896,968),hut('hut.middle',911,896,968),hut('hut.east',974,909,982)]
G['rhinostery']=[gold('rhinostery.building','M1249,974 H1312 A27,27 0 0 1 1312,1028 H1276 V1075 H1301 V1084 H1312 A27,27 0 0 1 1312,1138 H1308 V1152 H1243 V1137 A27,27 0 0 1 1249,1084 H1260 V1028 H1249 A27,27 0 0 1 1249,974 Z'),
 line('rhinostery.stairs-edge','M1243,1138 H1293'),
 '<path id="stairs.rhinostery" data-layer="stairs" class="rm-s-stair" d="'+' '.join(f'M{x},1152 V1171' for x in (1243,1248,1253,1258,1263,1268))+'"/>']
wb=[(1516,440),(1514,464),(1505,500),(1504,528),(1497,556),(1495,584),(1486,606),(1474,618),(1470,638),(1459,656),(1453,682),(1457,714),(1472,740),(1486,756),(1496,780),(1514,804),(1517,824),(1519,856),(1524,870),(1548,892)]
eb=[(1580,440),(1579,460),(1572,484),(1575,510),(1562,544),(1560,580),(1555,600),(1536,624),(1533,642),(1536,662),(1524,684),(1521,702),(1545,728),(1566,750),(1579,772),(1580,790),(1576,810),(1583,824),(1596,834)]
bank=lambda i,p:f'<path id="{i}" data-layer="water" class="rm-s-decoration" data-unreached="1" d="{P(p,False)}"/>'
G['shore']=[f'<path id="water.lake" data-layer="water" class="rm-f-pond" d="{P(L)}"/>',
 f'<path id="water.river" data-layer="water" class="rm-f-pond" d="{P(wb+eb[::-1])}"/>',bank('river.bank-west',wb),bank('river.bank-east',eb)]
S=open('decor.svg').read()
for g,e in G.items():
    S=re.sub(r'(<g id="%s"[^>]*>\n)'%g,lambda m:m.group(1)+'\n'.join(e)+'\n',S)
open('out/decor.svg','w').write(S)
