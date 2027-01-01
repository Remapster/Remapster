import json
p='out/handoff.json'; d=json.load(open(p))
d.append({"id":"dynamis-d-over-water","for":["reviewer"],"applies_to":{"box":[1020,895,1215,960]},"text":"The name Dynamis - Windurst [D] stands on the lake, as dynamis-name asks for it beside the hourglass at (1024,912) and there is no free land there. `svgq.py labels` therefore says 'over water'. It stands about 44 px from the hourglass with no leader: a leader would cross the tower's wall and a sunk wall, and nothing else is near enough to be mistaken for it."})
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
p='out/report.md'; s=open(p).read()
a,b=s.split('## The remarks\n'); 
b=b.replace('There were no open findings. Nothing else in the decor or the labels changed.','There were no open findings. This round only added the two Dynamis names; decor.svg and the twelve other labels are as they were.')
b=b.replace('- pond-green-water: done.','''- dynamis-name: done. "Dynamis - Windurst" stands on one line above the north wall of the court, next to the way in at (328,1574). "Dynamis - Windurst [D]" stands on two lines on the lake, right of the tip of the ring at Heavens Tower, next to the hourglass at (1024,912). Both have the type door and no leader.
- pond-green-water: done in an earlier run, kept.''',1).replace('- labels-dots-inside: done,','- labels-dots-inside: done in an earlier run, kept,')
b=b.replace('## Unsure\n','''## Unsure
- Dynamis - Windurst [D]: it lies on water and about 44 px from the hourglass, just past the 40 px within which a door's name needs no leader. I left the leader out, as it would cross two lines for a very short way.
- The preview shows no markers, so I could not see how the icons of the two ways in sit beside their names.
''')
open(p,'w').write(a+'## The remarks\n'+b)
