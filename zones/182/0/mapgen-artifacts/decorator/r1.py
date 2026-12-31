import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='gate-building':
        e['text']=e['text'].replace(' The lines across the way south of it are the drawbridge, not a barrier and not stairs.',' The drawbridge south of it is plain floor between its side walls (F001).'); e['applies_to']['box']=[338,1068,1483,1206]
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F001","reply":"fixed","text":"The drawbridge shape is taken out whole: both frames, all lines across the way and the two lengthwise lines. The deck is now plain floor between the side walls that were there, open from the gate to the middle arena.","changed":["drawbridge"]}],open('out/replies.json','w'),indent=1)
t=open('out/report.md').read()
t=t.replace('round r0','round r1',1).replace('There were no remarks and no findings. ','There are no remarks. Finding F001 is fixed: the drawbridge looked like a barrier, so its lines are gone and the deck is plain floor. The changed end lines of the floorplan touch nothing here. ').replace(' The drawbridge south of it is a decoration.',' The drawbridge south of it is plain floor.')
open('out/report.md','w').write(t)
