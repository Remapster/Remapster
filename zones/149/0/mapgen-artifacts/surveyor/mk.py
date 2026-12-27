import json
d=json.load(open('out/trim.json'))
f,u=d['trims']
for o in f['ops']:
    if o.get('names')==['_davoi_house4']: o['why']='orc huts on stilts: roof and deck hide the ground people walk on beneath'
w={'why':0}
u['ops']=json.loads(json.dumps(f['ops']))
for t,why in zip(u['target'],["the abbey hill over the cave mouth to Monastic Cavern","the rock and gangway over the ground below Devil's Finger","the lift's upper landing and tower over its foot"]):
    b=t['box']; u['ops'].append({"op":"cut","above":2.5,"box":[b[0]-.5,b[1]-.5,b[2]+.5,b[3]+.5],"why":why})
json.dump(d,open('out/trim.json','w'),indent=1)
