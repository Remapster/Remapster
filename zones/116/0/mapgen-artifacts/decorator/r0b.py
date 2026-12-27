import json
d=json.load(open('out/labels.json'))
for l in d['labels']:
    if l['id']=='exit.zone_line:z380':
        l['label'].update(align='center',offset=[-85,72])
        l['note']+='; moved under its arrow, to make way for the given position of Lake Tepokalipuka'
json.dump(d,open('out/labels.json','w'),indent=2,ensure_ascii=False); open('out/labels.json','a').write('\n')
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='sea-east-of-coast':
        e['text']="The shore line ends at (1596,1852), as on the game map. The water goes on from there to the edge of the map (S-05), so its north edge has no line east of that point; compose fades it. The same holds at the Windurst crest between (390,1304) and (547,1315), where the game map puts the Windurst emblem."
h.append({"id":"lake-name-given-position","for":["reviewer"],"applies_to":{"box":[654,1315,808,1375]},
"text":"Lake Tepokalipuka stands exactly where water-names.json puts it, close to where the game map prints it. svgq labels reports the grid line y=1344 there: it runs through the gap between the two lines of the name and touches no letter. The name is about 135 px south of the lake. The game map has a leader there; it is left out, as lakes are named without one (N-08) and water-names.json gives none. If the name reads as too far from its lake, a leader to the water would be the remedy."})
json.dump(h,open('out/handoff.json','w'),indent=2); open('out/handoff.json','a').write('\n')
