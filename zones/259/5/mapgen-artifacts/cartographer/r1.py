import json
p='out/drawing.svg';s=open(p).read()
old='<path id="ledge-18" class="rm-s-wall_built" data-layer="walls" d="M1079,1120 L1079,1151 L1055,1151 L1055,1217 L1121,1217 L1121,1193 L1280,1193 L1280,1175 L1121,1175 L1121,1151 L1097,1151 L1097,1120"/>'
assert s.count(old)==1 and 'ledge-21"' not in s and 'floor-32"' not in s
new='''<path id="floor-32" class="rm-f-floor_built" data-layer="context" d="M1280,1175 L1316,1175 L1316,1193 L1280,1193 Z"/>
<path id="ledge-18" class="rm-s-wall_built" data-layer="walls" d="M1079,1120 L1079,1151 L1055,1151 L1055,1217 L1121,1217 L1121,1193 L1280,1193"/>
<path id="ledge-21" class="rm-s-wall_built" data-layer="walls" d="M1280,1175 L1121,1175 L1121,1151 L1097,1151 L1097,1120"/>'''
open(p,'w').write(s.replace(old,new))
p='out/handoff.json';h=json.load(open(p))
for e in h:
    if e['id']=='south-room-stairs':
        e['text']="Stairs climb east here, from about x 1248 to 1280, over the full width of the way (y 1175 to 1193). The game map marks them with one cross line and closes the end; the way is drawn open and fades out past 1280 on purpose, as on maps 2 and 15 (F002). No exit or passage is listed here, so no data says where it leads."
        e['applies_to']={"box":[1248,1175,1316,1193]}
json.dump(h,open(p,'w'),indent=1)
json.dump([{"id":"F002","reply":"fixed","text":"The end at x 1280 is open between y 1175 and 1193. The floor runs on 36 px in context (floor-32) and fades out. The closed line is now two sides, ledge-18 and ledge-21.","changed":["ledge-18","ledge-21","floor-32"]}],open('out/replies.json','w'),indent=1)
p='out/report.md';r=open(p).read()
a="- The ends of the south room's way and of the south-east way: closed as on the game map. No data says where the stairs or the carved slab lead."
assert a in r
r=r.replace(a,"- Where the south room's stairs lead (no exit or passage is listed), and what lies behind the carved slab at the south-east end, which stays closed as on the game map.")
open(p,'w').write(r+"\n## Round r1\n- F002: the end of the south room's stairs is open now and fades out, as the finding says maps 2 and 15 draw it. The game map closes it.\n")
