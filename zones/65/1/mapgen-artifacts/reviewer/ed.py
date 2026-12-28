import json,sys
p='out/review-delta.json';d=json.load(open(p))
t,o,n=sys.argv[1:4]
f=[x for x in d['new'] if x['title'].startswith(t)];assert len(f)==1 and o in f[0]['text']
f[0]['text']=f[0]['text'].replace(o,n);json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
