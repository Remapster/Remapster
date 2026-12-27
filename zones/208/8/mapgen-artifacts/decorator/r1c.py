import json
p='out/handoff.json'; h=json.load(open(p))
h[0].pop('meant',None)
h.append({"id":"pit-bowl-cut-off","for":["reviewer"],"meant":True,"applies_to":{"box":[846,844,952,930]},"text":"The bowl of the G-7 chamber is cut off from the hall by its rim, as the cartographer's pit-rim says: people drop in and leave through the trap floor."})
json.dump(h,open(p,'w'),indent=2)
