import re,json
R=lambda a,b,c,d:f"M{a},{b} L{c},{b} L{c},{d} L{a},{d} Z"
G={'north-chamber':R(912,668,951,676)+' '+R(969,668,1008,676),
'north-east-walk':R(1296,796,1335,804)+' '+R(1353,796,1392,804),
'west-chamber':R(572,1008,580,1047)+' '+R(572,1065,580,1104),
'east-chamber':R(1340,1008,1348,1047)+' '+R(1340,1065,1348,1104)}
s=open('out/decor.svg').read()
for a,d in G.items():
    s,n=re.subn(rf'<path id="gate.{a}"[^>]*/>',f'<path id="gate.{a}" class="rm-f-paper rm-s-building" data-layer="landmarks" d="{d}"/>',s); assert n==1
open('out/decor.svg','w').write(s)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='gate-bars': e['text']="The bars at the four passages (north 960 672, north-east 1344 800, west 576 1056, east 1344 1056) are the round gates, which the game map draws as thick bars wider than the hall. Since F003 they are paper with a building outline, 39 by 8 px on each side of the way, as on the other maps of the zone. They stand at the gate's place in the data, up to 9 px from the game map's bar, and lie on the hall's end wall on purpose: decor-check reports the eight halves for that."
    if e['id']=='south-room-stairs-drawn': e['text']+=" Since F002 the way is open past x 1280; the flight still ends there, where this map's floor ends."
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F003","reply":"fixed","text":"All four gates are now rm-f-paper rm-s-building on landmarks: one bar of 39 by 8 px on each side of the way, centred on the gate's place in the data, with the way between them open.","changed":["gate."+a for a in G]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace('as thick bars that are open at the walkway','as outlined bars in the paper colour, open at the walkway')
r+='''
## Round r1

- F003: fixed. The gate bars have the drawing of the zone's other maps, 39 by 8 px on each side of the way.
- The south room's way is now open at its east end (F002, the cartographer's). The stairs there still fit and are unchanged.
'''
open('out/report.md','w').write(r)
