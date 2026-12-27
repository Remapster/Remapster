import json,sys
p='out/review-delta.json'
d=json.load(open(p))
d['new']+=json.load(open(sys.argv[1]))
json.dump(d,open(p,'w'),indent=1)
