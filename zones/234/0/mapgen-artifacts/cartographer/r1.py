import json
json.dump([{"id":"F015","reply":"fixed","text":"Added wall-43, one natural line along the foot of the bank from 534,903 to 554,934, where it joins wall-t986b7. The heights agree: 8 to 4.3 at y 912, 8 to 2.9 at y 928. North of y 903 the ground stays open, so the way from the mine mouth round onto the ramp is free.","changed":["wall-43"]}],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
h.append({"id":"mine-bank","for":["decorator","reviewer"],"text":"wall-43 is the bank between the ground before the mine (8 yalm) and the ramp beside it. Its north end at 534,903 is free on purpose: people walk round it there onto the ramp. Keep the ground between it and wall-t754d1 clear.","applies_to":{"box":[526,890,570,936]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','a').write('''
# Round r1

- F015: fixed. The bank beside the ramp to the Zeruhn Mines has a natural line, wall-43, from 534,903 to the cliff at 554,934. The ground north of it stays open, as people walk round there.
- brief.md changed only by my own handoff notes; nothing else in the drawing changed.
''')
