import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({"I-8":"as before: hall's east end, way to 129/6 open and fading, shaft closed","I-9":"as before: way to 129/9 open and fading, tip of the shaft"})
json.dump(d,open(p,'w'),indent=1)
