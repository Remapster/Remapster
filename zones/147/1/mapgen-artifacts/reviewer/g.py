import json
p='out/review-delta.json'; d=json.load(open(p)); f=d['new'][2]
f['ids'].remove('wall-t05f25'); t=f['text']
for a,b in [("1.5 to 1.7 yalm high","about 2 yalm high (top about 0.9, mud -1.0)"),(", (724,1346) and (1271,758)"," and (724,1346)"),("F-9, G-9, J-6, E-11, F-11","F-9, G-9, F-11")]:
    assert a in t,a
    t=t.replace(a,b)
f['text']=t; json.dump(d,open(p,'w'),indent=1)
print(t); print(len(d['coverage']),[(x['role'],x['severity']) for x in d['new']])
