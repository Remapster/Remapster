import json,re
h=json.load(open('out/handoff.json'))
h=[e for e in h if e['id']!='sea-name-box']
h.append({"applies_to":{"box":[780,1660,934,1728]},"for":["reviewer"],"id":"sea-name-box","meant":True,"text":"The label check says that Sea of Zafmlug crosses wall-62. Only the empty corner of its box, right of the word SEA, does: the letters stand in open water, about 15 px or more from the shore. The name keeps the place given in water-names.json."})
json.dump(h,open('out/handoff.json','w'),indent=2)
r=open('out/report.md').read()
whole=r[r.index('## The whole map'):]
new='''# Decorator, map 25/0, r0

## This round

The regeneration ticket asks for the water names at the places of `water-names.json`, with the sea drawn on under them to the edge of the map.

- **Sea of Zafmlug** and **Cascade Edellaine** stand exactly at the given places, with the given line breaks.
- **Rafeloux River** is on two lines as given, but 6 px west and 21 px north of its place: the river bank ran through its lower corner there.
- The three labels took over the ids of `water-names.json`.
- **The sea** needed no change: it was already drawn to the edge of the map and follows the coast in this drawing point for point. In the preview it has colour under the whole name and past it.
- Nothing else in `decor.svg` or the exit labels changed. There were no findings and no feedback to answer.

'''
whole=whole.replace('## Unsure\n\n','''## Unsure

- The label check still names Sea of Zafmlug, since the empty corner of its box lies over the shore. The letters are clear of it. It is in the handoff as meant.
- The last run had moved the sea's name clear of the compass. The preview shows no compass, so I could not see whether it finds room beside the name's new place.
''')
open('out/report.md','w').write(new+whole)
