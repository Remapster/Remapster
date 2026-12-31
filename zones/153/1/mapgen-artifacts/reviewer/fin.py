import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is easy to follow and agrees with the data, and all three new remarks and the change to floor-5 are in it. One thing misleads: the chamber in F-4 is drawn as part of an open loop, though root bars close both its mouths and nobody gets in. Beside that, scraps of floor lie on the west pool at the tunnel mouth."
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
print(len(d['coverage']),d['remarks'],[ (n['severity'],n['title']) for n in d['new']],[(c['id'],c['status']) for c in d['changes']])
