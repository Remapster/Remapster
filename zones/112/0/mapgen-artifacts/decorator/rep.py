import json
w=lambda p,o:open(p,'w',encoding='utf-8').write(json.dumps(o,indent=2,ensure_ascii=False)+'\n')
w('out/replies.json',[{"id":"F012","reply":"fixed","text":"Added the label \"Dynamis - Xarcabard\", type door, on one line north of the road, x 1296 to 1516, y 1130 to 1158, without an exit arrow. A straight leader of 20 px crosses only wall-tf57b5. Its dot is at (1311, 1183), not (1318, 1178): there it was only 4.5 px from the wall, here it is about 10 px from both walls. I take the hieroglyphics for a teleport, as the brief's table of exits lists the zone there.","changed":["exit-name.dynamis-xarcabard"]}])
p='out/handoff.json'; h=json.load(open(p,encoding='utf-8'))
h.append({"id":"dynamis-name-dot","for":["reviewer"],"text":"The dot of the label Dynamis - Xarcabard is at (1311, 1183), about 12 px west of the marker at (1322, 1178), on purpose: the marker lies close to the road's walls, and its place is set by hand and not exact.","applies_to":{"box":[1290,1125,1525,1200]}})
w(p,h)
p='out/report.md'; s=open(p,encoding='utf-8').read()
s=s.replace('\n## Unsure\n','''
## Round r1

- F012: fixed. "Dynamis - Xarcabard", type door, stands north of the Beaucedine road at x 1296 to 1516, y 1130 to 1158, with a short straight leader and no exit arrow. The name comes from the brief's table of exits. The dot is at (1311, 1183), in the middle of the road, about 12 px west of the marker.
- Nothing else changed. The checks of labels and leaders pass.

## Unsure
''',1)+'- The place of the Dynamis - Xarcabard entrance is set by hand in the data and not exact, so the dot may be a few px off.\n'
open(p,'w',encoding='utf-8').write(s)
