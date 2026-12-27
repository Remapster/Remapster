import json
h=[e for e in json.load(open('out/handoff.json')) if e['id']!='wreck-deck-edge']
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F003","reply":"fixed","text":"The arrow stands 8 px farther north, in the same size and direction. Its tip is now at about (1238,1064), some 16 px from the shore wall and clear of the mouth of the plank way. The arrow still crosses ledge-2, and the tail stays on the plateau.","changed":["drop.east-plateau"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace('# Decorator report, 55/2, round r0\n\nThere were no remarks and no findings.','# Decorator report, 55/2, round r1\n\n## This round\n\n- F003: the east arrow is moved 8 px north, so its head has clear floor.\n- The floorplan changed at the wreck: the stern deck has its front line, open at the steps. My steps fit that opening and stay as they were. The line I asked for is drawn, so that handoff is gone.\n\nThere are no remarks.')
r='\n'.join(l for l in r.split('\n') if 'wreck-deck-edge' not in l)
open('out/report.md','w').write(r)
