import json
H=json.load(open('out/handoff.json'))
for e in H:
    if e['id']=='name-hall-of-transferrence': e['text']='The name belongs to the round platform at 832,704, a teleport to zone 14. A short leader with its dot in the middle of the platform joins them, as the name stands between two islands. It crosses only the outline of the northwest island. No arrow, as it is a teleport.'
json.dump(H,open('out/handoff.json','w'),indent=2)
L=json.load(open('out/labels.json')); e=L['labels'][-1]; e['note']+=', with a leader, as it stands between two islands'; json.dump(L,open('out/labels.json','w'),indent=2)
json.dump([{"id":"F007","reply":"fixed","text":"A short straight leader runs from the right end of the name to the platform, its dot in the middle at 832,704. It crosses only the outline of the northwest island. The name stays where it was, and there is no arrow.","changed":["teleport-hall-of-transferrence"]}],open('out/replies.json','w'),indent=2)
r=open('out/report.md').read()
r=r.replace(', round r1\n',', round r2\n\n## Round r2\n- **F007**: done. The name Hall of Transferrence has a short leader to the teleport platform at (832, 704), so it no longer reads as the name of the west island. The name itself did not move.\n',1).replace('with no arrow and no leader.','with no arrow. Its leader came in round r2.')
open('out/report.md','w').write(r)
