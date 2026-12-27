import json
q='out/labels.json'; d=json.load(open(q))
d['labels'].append({"id":"place.amaryllis-tower","type":"place","anchor":{"map":[1024,800]},
 "label":{"text":"Amaryllis Tower","offset":[0,112],"align":"center","valign":"middle"},
 "note":"gamemap: printed at (1022, 367), under the title in the banner; stands under the central hall instead, as F002 asks"})
json.dump(d,open(q,'w'),indent=2)
h='out/handoff.json'; e=json.load(open(h))
e[0]={"id":"title-amaryllis-tower","for":["reviewer"],"text":"The game map prints Amaryllis Tower under the title in the banner. Here it is a place label under the central hall (F002). The title HORUTOTO RUINS itself is left to mapgen.","applies_to":{"box":[880,880,1170,945]}}
json.dump(e,open(h,'w'),indent=1)
json.dump([{"id":"F002","reply":"fixed","text":"Amaryllis Tower is now a place label, centred under the central hall at (1024, 912), between two horizontal grid lines and clear of every line.","changed":["place.amaryllis-tower"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
i=r.index('- "Amaryllis Tower"'); r=r[:i].rstrip()+'\n\n## r1\n\n- **F002**, fixed: Amaryllis Tower is a place label under the central hall, at (1024, 912). In r0 I had left the name to the title.\n'
open('out/report.md','w').write(r)
