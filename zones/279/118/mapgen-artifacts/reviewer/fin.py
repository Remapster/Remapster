import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="One square stone arena with a closed, straight rim and four equal braziers at their true places. The floor is even and ends on the rim. It follows the rules for a single arena without an exit (T-06), and nothing was found to change."
json.dump(d,open(p,'w'),indent=1); print(len(d['coverage']),d['new'])
