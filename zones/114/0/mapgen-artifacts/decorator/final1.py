import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='middle-exit-box': e['text']=e['text'].rstrip()+" The same holds for what it reports there on ledge-8, ledge-9 and the arrows drop.court-east and drop.gate-middle."
h+=[{"id":"middle-court-arrows","for":["reviewer"],"applies_to":{"box":[968,1030,1068,1084]},
"text":"The red arrows at the two tunnel mouths of the middle court (drop.gate-middle on ledge-9, drop.gate-cloister on ledge-10) have the smallest size allowed, 0.3. Their heads are about 8 px long and the court is 6 to 7 px wide between its lines, so they are turned along the court, and the back of each head lies on the line; the 2 px of free floor on both sides are not there. The leaders of Quicksand Caves and Cloister of Tremors now start inside the court, beside the mouth, as the arrows stand in the mouths. svgq.py leaders reports both on an arrow: it measures the arrow's box, and the strokes are clear."}]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
json.dump([{"id":"F009","reply":"fixed","text":"One rm-one-way stands across ledge-8 at 1052,1072, pointing east, at 0.4 of its size. Its tail is on the platform, its head on the desert; the tip ends at about x 1066, clear of the dashed tunnel and far from the name. As the cartographer asks for F008, ledge-9 and ledge-10 have a small arrow into the court too, at 0.3. They are turned along the court, as it is narrower than the head is long. To make room, the leaders of Quicksand Caves and Cloister of Tremors now start inside the court beside the mouths; the names did not move.","changed":["drop.court-east","drop.gate-middle","drop.gate-cloister","exit.zone_line:z36a","exit.zone_line:z36c"]}],open('out/replies.json','w'),indent=2)
r=open('out/report.md').read()
r=r.replace('run, round r0','run, rounds r0 and r1')
r=r.replace('## Not changed','''- F009, H-8, the middle court: a red arrow at its east end shows that people can only drop out to the desert.
- The same court: a small red arrow at each of its two tunnel mouths, on the cartographer's new ledges, shows the drop into the court.
- The leaders of the middle Quicksand Caves and of Cloister of Tremors start a few px further on, inside the court, to make room for these arrows. The names did not move.

## Not changed''')
r=r.replace('it still ends at 991,998.','it still ends at 991,998. The reviewer has passed this on as a finding for compose.')
r=r.replace('## Unsure of\n','''## Unsure of
- The two arrows at the tunnel mouths are as small as the style guide allows, and still fill the narrow court. The back of each head lies on the ledge line.
''')
open('out/report.md','w').write(r)
