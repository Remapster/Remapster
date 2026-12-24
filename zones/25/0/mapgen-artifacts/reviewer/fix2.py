import json
p='out/review-delta.json'; d=json.load(open(p))
for f in d['new']:
    if f['title']=='Trees stand on walls':
        f['ids'].append('conifer-157'); f['text']=f['text'].replace(" Right:"," L-11/a3 (conifer-157 on the north edge of the beach). Right:",1)
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
