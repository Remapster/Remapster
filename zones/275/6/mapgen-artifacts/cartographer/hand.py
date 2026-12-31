import json
p='out/handoff.json'; d=json.load(open(p))
d=[e for e in d if e['id'] not in('roots','roots-north')]
for e in d:
    if e['id']=='great-hall-bank':
        a="Whether people can drop down over the ledge was not measured here; F004 asks for a one-way arrow, as on 275/1 and 275/7."
        assert a in e['text']
        e['text']=e['text'].replace(a,"stops.geojson has drops from the bank down to the lower corner, west and north, with no way back up near there. This agrees with the one-way arrow of F004.")
for i,b,w in(('root-outline-north',[954,768,966,780],'wall-97'),('root-outline-west',[890,1024,902,1036],'wall-98')):
    d.append({"id":i,"for":["decorator","reviewer"],"applies_to":{"box":b},"text":f"Remark root-outline: the great root is {w} now, a closed natural wall with bare paper inside, and the floor is taken out there. It has no hole or pit mark on purpose, though the pictures show a small dark pit: the root fills it and people walk round it. Decorator: if your decor still has the root of F005 here (ids roots and roots-north), take it out, or the root is drawn twice. The outline takes the place of F005 and of the handoffs roots and roots-north. It is not in the middle of the hall, but about 6 px south of it, as in the data."})
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
