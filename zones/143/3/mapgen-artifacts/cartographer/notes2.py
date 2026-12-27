import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='north-gallery':
        a="It has no hole mark, as the game map shows it plain."
        assert a in e['text']
        e['text']=e['text'].replace(a,"It is marked as a hole (W-11): floor people walk on map 143/2 lies below, so compose fills it. The mill stands over its south edge.")
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F007","reply":"fixed","text":"wall-25 now has data-hole=\"1\" and compose fills it as a hole. The line was closed already and the floor has the same opening, so no shape changed.","changed":["wall-25"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("round r1\n\n## This round\n","round r2\n\n## This round\n- F007, fixed: the middle of the round cave in the north is marked as a hole, as floor of map 143/2 lies below it. No shape changed.\n\n## Round r1\n",1)
r=r.replace(": its middle could be marked as a hole there.",".")
open('out/report.md','w').write(r)
