import json,re
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='gate-bars':
        e['applies_to']={"box":[940,628,1388,1420]}
        e['text']="Each of the five gates to other maps has a bar on both sides of the way, as F001 asks. The way between them is open on purpose: people walk through. The north gate has bars though this map's game map draws none there; map 6 shows that gate."
json.dump(h,open('out/handoff.json','w'),indent=1)
ids=re.findall(r'id="(gate-bar-[^"]+)"',open('out/decor.svg').read())
json.dump([{"id":"F001","reply":"fixed","text":"All five gates, the north one too, now have a bar on each side of the way: 39 px long, 8 px thick, rm-f-paper rm-s-building on landmarks, the way open between them. They lie against the outer side of the canal's end wall, where the game map draws them.","changed":ids}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("round r0\n\nNo remarks and no findings in this round.","round r1\n\nF001: fixed. The five gates to other maps have a bar on each side of the way, as on the other maps of the zone.")
r=r.replace("the gate bars of the game map (door symbols), and crates","crates")
open('out/report.md','w').write(r)
print(ids)
