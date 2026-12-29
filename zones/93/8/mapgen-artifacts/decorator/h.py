import json
p='out/handoff.json'; h=json.load(open(p))
h.append({"id":"tone-seam","for":["reviewer"],"text":"In the preview the floor of the tunnel to the west hall turns lighter at a straight upright edge near x 840. No shape of the decor or the drawing has an edge there; it seems to come from the way compose lightens the floor with the height.","applies_to":{"box":[830,980,850,1002]}})
json.dump(h,open(p,'w'),indent=1)
