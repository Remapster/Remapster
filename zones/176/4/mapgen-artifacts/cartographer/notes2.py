import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id']!='west-caves']
h.append({"id":"west-caves","for":["decorator","reviewer"],"meant":True,"applies_to":{"box":[478,844,1150,1455]},
"text":"The caves in the west, and the ways between the crossings that belong to them, are closed off by ledges on purpose: people get in by dropping at the crossings, and out by the four steps of the tunnel in I-7 (tunnel-steps). They are reached ground, so their walls keep full strength."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
