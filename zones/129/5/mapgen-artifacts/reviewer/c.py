import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({
"I-8":"hall's east end and the way to 129/6 on the floor's edge; the shaft's east end closes as in the texture",
"I-9":"way to 129/9 runs on open and fading; the tip of the shaft matches the texture"})
json.dump(d,open(p,'w'),indent=1)
