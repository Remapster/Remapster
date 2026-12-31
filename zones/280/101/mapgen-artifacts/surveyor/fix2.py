import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='rock-shelf':
        e['text']=e['text'].replace("The data has no floor on it, so it is no target.","The data has some floor on it that nobody reaches, so it is no target.")
    if e['id']=='far-land':
        e['text']=e['text'].replace("are out of reach, with no floor in the data.","are not part of the floor people reach.")
json.dump(h,open(p,'w'),indent=1,ensure_ascii=False)
