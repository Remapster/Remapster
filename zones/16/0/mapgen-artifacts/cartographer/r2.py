import json
p='out/drawing.svg'; s=open(p).read()
for a,b in (('M834,1051 L834,1076','M834,1051 L834,1070'),('M820,1083 L834,1083','M820,1083 L832,1083')):
    assert s.count(a)==1; s=s.replace(a,b)
open(p,'w').write(s)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='fences-way-in':
        e['applies_to']['box']=[828,1068,866,1160]
        e['text']+=" The gap near 834,1077, between wall-34 and wall-65, is the only way to the north lobe (F-8) and the south-west end (E-9), with the receptacles _0g4 and _0g5. It is about 4 yalms wide in the data and drawn about 10 px wide on purpose (finding F005)."
    if e['id']=='fences-unsure':
        e['text']+=" The way to the north-west of the island depends on two of them: wall-64 closes the north edge and wall-65 the west edge, so that only the gap near 834,1077 is left. If people can walk through these two, that way is open much wider."
json.dump(h,open('out/handoff.json','w'),indent=2)
json.dump([{"id":"F005","reply":"fixed","text":"wall-34 now ends on wall-36 at 834,1070 and wall-65 ends at 832,1083. That leaves about 10 px of free floor between the lines. wall-64 and wall-65 stay. The gap is in the handoff fences-way-in, and fences-unsure says that this way depends on wall-64 and wall-65.","changed":["wall-34","wall-65"]}],open('out/replies.json','w'),indent=2)
r=open('out/report.md').read()
r=r.replace('round r1 of the regeneration\n','round r2 of the regeneration\n\n**Finding F005: fixed**\n- The gap near 834,1077, the only way to the north-west of the South-West Island, now has about 10 px of free floor: wall-34 ends at 834,1070 and wall-65 at 832,1083.\n',1)
r=r.replace('**Finding F003: fixed**','**From round r1: finding F003, fixed**').replace('has to be tried in the game.\n','has to be tried in the game. The way to the north-west depends on two of them, wall-64 and wall-65.\n',1)
open('out/report.md','w').write(r)
