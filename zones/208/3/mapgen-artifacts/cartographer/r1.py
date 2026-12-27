import re,json
P='out/drawing.svg'; s=open(P).read()
def d(t,close=False): return 'M'+' L'.join(t.split())+(' Z' if close else '')
def getd(i): return re.search(r'<path id="'+i+r'"[^>]* d="([^"]*)"',s).group(1)
def setd(i,v):
    global s
    s,n=re.subn(r'(<path id="'+i+r'"[^>]* d=")[^"]*',lambda m:m.group(1)+v,s); assert n==1,i
def after(i,x):
    global s
    s,n=re.subn(r'(<path id="'+i+r'"[^>]*/>\n)',lambda m:m.group(1)+x+'\n',s); assert n==1,i
def rep(v,a,b):
    assert v.count(a)==1,(a,v.count(a)); return v.replace(a,b)
# F001: no ring, tunnel's round end
s,n=re.subn(r'<path id="wall-t359fa"[^>]*/>\n','',s); assert n==1
endN='1446,742 1434,738 1413,734 1402,734 1394,738 1387,743 1382,750 1380,758'
endS='1380,758 1381,765 1386,772 1392,777 1405,779 1412,776 1419,773 1437,776 1456,783'
setd('wall-20',d(endN)); setd('wall-21',d(endS))
v=getd('floor-18'); a=v.index('L1464,748'); b=v.index('L1456,783')
setd('floor-18',d(' '.join(endN.split()[::-1]))+' '+v[a:b].strip()+' L'+' L'.join(endS.split()[::-1][:-1])+' Z')
# F002: ledges; the two cave floors meet along the rim
north='1427,720 1418,722 1404,721 1397,718 1390,718 1383,722 1374,727 1369,735 1365,740'
south='1358,753 1360,760 1361,770 1363,776 1368,781'
rim=(north+' '+south).split()
v=getd('floor-16')
old='L1417,714 L1395,718 L1374,730 L1362,742 L1358,762 L1368,781'
rocks=['1349,697 1351,688 1361,681 1372,680 1370,690 1358,699 1351,699','1307,728 1315,730 1318,737 1318,744 1311,742 1307,734']
setd('floor-16',rep(v,old,'L1417,714 L'+' L'.join(rim))+' '+' '.join(d(r,True) for r in rocks))
s=s.replace('<path id="floor-16" class="rm-f-floor_field" data-layer="floor-L0"','<path id="floor-16" class="rm-f-floor_field" data-layer="floor-L0" fill-rule="evenodd"')
v=getd('floor-17').split(' Z')[0]
i=v.index('L1368,781')
setd('floor-17','M1427,720 '+v[v.index('L1437,731'):i]+'L'+' L'.join(rim[::-1][:-1])+' Z')
s=s.replace('data-layer="floor-L1" fill-rule="evenodd"','data-layer="floor-L1"')
W='<path id="%s" class="rm-s-wall" data-layer="walls" d="%s"/>'
after('wall-t969cc','\n'.join([W%('ledge-25',d(north)),W%('ledge-26',d(south)),W%('wall-23',d(rocks[0],True)),W%('wall-24',d(rocks[1],True))]))
# F005
cap='563,1165 546,1165 538,1161 534,1153 537,1144 551,1139 563,1139'
v=getd('floor-1'); a=v.index('L546,1165'); b=v.index('L627,1139')
setd('floor-1',v[:a]+'L563,1165 L563,1139 '+v[b:])
after('floor-1',f'<path id="floor-22" class="rm-f-floor_field" data-layer="floor-L0" d="{d(cap,True)}"/>')
setd('wall-3',d(cap)); setd('wall-t84777',rep(getd('wall-t84777'),'L546,1165','L563,1165')); setd('wall-t9b55a',rep(getd('wall-t9b55a'),'M551,1139','M563,1139'))
# F006
for i in('floor-15','floor-19'): s=rep(s,f'<path id="{i}"',f'<path id="{i}" data-covered="no"')
open(P,'w').write(s)
h=[e for e in json.load(open('out/handoff.json')) if e['id'] not in('sinkhole-is-hole','cave-rocks')]
for e in h:
    if e['id']=='lower-tunnel-apart': e['text']="The lower tunnel is joined to the cave only by the trap floor in the sand pit at K-6, through which people drop. So the reach check calls exit z5se not reachable. That is right as drawn. The game map leaves this tunnel out."
    if e['id']=='tunnel-under-cave': e['text']="The dashed line in and beside the sand pit is the lower tunnel's wall with its round west end, under the cave. The trap floor _5sn above it is plain floor (R-07). The solid cave wall across the tunnel at u 1446 to 1456 is the upper cave's edge, and people walk under it."
h.append({"id":"sand-pit-rim","for":["decorator","reviewer"],"applies_to":{"box":[1354,714,1430,784]},"text":"The ledge round the sand pit is open on the west, about from (1365,740) to (1358,753), where the slope is gentler. On the south and east the pit's floor climbs to the cave's wall itself, so no ledge stands there."})
h.append({"id":"rock-outlines","for":["decorator","reviewer"],"applies_to":{"box":[1306,679,1374,746]},"text":"The two closed outlines in the cave are solid rocks (wall-23, wall-24), no holes. They need no stencil."})
json.dump(h,open('out/handoff.json','w'),indent=1)
