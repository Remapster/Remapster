import json,sys
p='out/review-delta.json';d=json.load(open(p))
d['changes'].append(dict(id=sys.argv[1],status=sys.argv[2],why=sys.argv[3]));json.dump(d,open(p,'w'),indent=1)
