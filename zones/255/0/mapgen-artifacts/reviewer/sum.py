import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="A closed arena, drawn cleanly: rim, six free-standing pillars, two half pillars and three shut doors match the data. The closing line in the south stays within about 1.6 yalms of the floor people reach, and the crystals show why it is there; the unreached end behind it is paler. No findings."
json.dump(d,open(p,'w'),indent=1)
print(len(d['coverage']),d['new'],d['changes'],d['remarks'])
