import json
print(json.dumps([f for f in json.load(open('findings.json')) if isinstance(f,dict)] if isinstance(json.load(open('findings.json')),list) else json.load(open('findings.json')),indent=0)[:5000])
json.dump([{"id":"F001","reply":"refused","text":"The finding rests on the old drawing. Since F002 the western valley counts as reachable, through the tunnel from map 96/2, and wall-64 and wall-65 are back at full strength in the new drawing.svg. Towers at half opacity would now be paler than the walls they stand on. I tried data-unreached=\"1\" on the five shapes: compose takes it on landmarks. I took it off again, so the shapes are as in r0. If the ruling on F002 makes the valley unreached again, the mark should go on all five.","changed":[]}],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='west-valley-towers-drawn':
        e['text']+=' Their lines have full strength like the walls of the valley, which counts as reachable since F002; see the reply to F001.'
json.dump(h,open('out/handoff.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace('- Whether the towers in the west valley belong on the map, as nobody reaches the valley.\n','- The towers in the west valley follow the ruling on F002: if the valley counts as unreached again, their lines should be paler too.\n')
r=r.replace('# Decorator, map 96/1, round r0\n\nNo remarks and no findings were open.','# Decorator, map 96/1, round r1\n\n- **F001**, towers in full ink: refused. The new drawing has the valley as reachable, with its walls at full strength, so the towers keep theirs. Nothing in the decor or the labels changed in this round.\n- No remarks are open.')
open('out/report.md','w').write(r)
