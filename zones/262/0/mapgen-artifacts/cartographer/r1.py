import json,re
p='out/drawing.svg'; t=open(p).read()
def sub(id,a,b):
    global t
    m=re.search(r'<path id="%s"[^>]*/>'%id,t); o=m.group(0); assert o.count(a)==1,(id,a,o.count(a)); t=t.replace(o,o.replace(a,b))
sub('wall-91',' L1356,1403 L1354,1392 L1356,1371 L1354,1355 L1354,1354','')
sub('wall-17','L816,1484 L823,1489 L834,1489 L840,1481','L822,1484 L823,1491 L833,1491 L834,1484 L840,1481')
sub('floor-2','L816,1484 L823,1489 L834,1489 L840,1481','L822,1484 L824,1480 L828,1479 L832,1480 L834,1484 L840,1481')
sub('wall-26','L634,1496 L668,1485 L702,1490 L738,1484 L768,1500','L634,1497 L658,1493 L674,1479 L683,1461 L695,1450 L711,1449 L723,1457 L732,1474 L746,1489 L768,1502')
open(p,'w').write(t)
H=json.load(open('out/handoff.json'))
for h in H:
    i=h['id']
    if i=='coast-south-west': h['text']='The data ends straight here. The coast from (524,1440) to (860,1500) is drawn freely, after the game map, with an inlet between the two tips at about (703,1450). On the game map a channel runs through there to the river; in the data the river ends at a bank at y 1430, so a narrow land bridge stays between the river and the inlet. The inlet is sea.'
    if i=='open-coasts': h['text']='The banks end open where the data ends: rivers in the north, west and east, and the west coast at (523,1286). Let water fade out there. In the south-east my coast ends at the corner (1352,1425), where coast.south-east carries it on; the land runs on behind it as on the game map.'
    if i=='sand-clearing-added': h['text']='The sand clearing and its path are real floor that the game map leaves out (it has trees there). Keep trees off it. The shaft at its south end (828,1486) drops to about -7 yalms and leads to no known floor: it is marked as a pit.'
json.dump(H,open('out/handoff.json','w'),indent=1)
