import json,sys
p='out/labels.json';d=json.load(open(p));l=d['labels'][0]
x,y,a,g,n=map(float,sys.argv[1:])
l['label']['offset']=[round(l['anchor']['map'][0]+l['label']['offset'][0]-x),round(l['anchor']['map'][1]+l['label']['offset'][1]-y)]
l['anchor']['map']=[x,y]; l['arrow']={"angle":a,"gap":g,"length":n}
json.dump(d,open(p,'w'),indent=2)
