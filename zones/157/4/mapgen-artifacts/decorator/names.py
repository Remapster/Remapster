import json
p='out/labels.json'; d=json.load(open(p))
d['labels']=[l for l in d['labels'] if not l['id'].startswith('platform.')]
T="Lower\nDelkfutt's Tower"
for i,a,o,al,at,where in [
 ('nw',(853,811),(7,-75),'center','bottom','above the hall'),
 ('e',(1301,1045),(56,0),'left','left','right of the hall'),
 ('sw',(811,1237),(-46,73),'center','top','below the hall')]:
    d['labels'].append({"id":"platform."+i,"type":"door","anchor":{"map":list(a)},
     "label":{"text":T,"offset":list(o),"align":al,"valign":"middle"},
     "leader":{"points":[],"shape":"straight","attach":at,"start":"dot"},
     "note":"feedback: platform-names, the teleport on this platform. The name is too long for the hall beside the platform, so it stands %s with a leader, on two lines"%where})
json.dump(d,open(p,'w'),indent=1)
