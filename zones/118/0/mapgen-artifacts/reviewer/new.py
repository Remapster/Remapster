import json,sys
p='out/review-delta.json';d=json.load(open(p));d["new"].append(json.load(sys.stdin));json.dump(d,open(p,'w'),indent=1);print(len(d["new"]),"findings")
