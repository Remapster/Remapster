import json,sys
p='out/review-delta.json'; d=json.load(open(p)); f=json.load(open(sys.argv[1]))
d['new']=[n for n in d['new'] if n['title']!=f['title']]+[f]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
