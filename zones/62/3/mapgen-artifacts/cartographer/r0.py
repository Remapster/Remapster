p='out/drawing.svg'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:50]); s=s.replace(a,b)
old=' L1366,586 L1353,591 L1353,623 L1351,641 L1353,680 L1351,688 L1347,693 L1341,693 L1337,687 L1335,680 L1335,658 L1328,642 L1339,621 L1335,611 L1335,600 L1337,591'
mid=' L1330,590 L1325,582 L1322,572 L1325,564 L1333,559 L1342,557 L1349,557 L1361,566 L1383,568'
r(old+mid,' L1376,586 L1376,567 L1383,568')
r(old+'"',' L1376,586"')
r('M1337,591'+mid,'M1376,567 L1383,568')
i=s.index('<path id="wall-30"'); j=s.index('\n',i); s=s[:i]+s[j+1:]
i=s.index(' M1343,572 L1342,583'); j=s.index('Z',i); s=s[:i]+s[j+1:]
r('<g id="north-branch" data-name="North branch">\n','<g id="north-branch" data-name="North branch">\n<path id="floor-2" class="rm-f-floor_field" data-layer="context" d="M1376,567 L1361,566 L1344,567 L1344,586 L1376,586 Z"/>\n')
open(p,'w').write(s)
