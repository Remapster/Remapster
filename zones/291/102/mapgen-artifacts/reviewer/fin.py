import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="One clearing, closed all round, with a belt of bamboo round its rim and the carved stone slab in the north-west. The edge follows the reached floor in a plain line, and the slab sits where texture and heights have it. I found nothing to change."
d['remarks']={"decorator:wood-round-the-arena":"followed"}
json.dump(d,open(p,'w'),indent=1)
