import json
p='out/review-delta.json'; d=json.load(open(p))
d["new"][1]["text"]="The tail of drop-middle lies on the south wall wall-t8100f at about (1367,925) and its tip on the same wall at about (1463,935). E-09 wants the tail on the high floor and the head on the low floor. Moving it straight north does not work, as the shaft then meets the north wall at about (1398,920). By my estimate about 6 px east with a turn of 5 instead of 7 degrees brings both ends onto floor, with the tail still west of ledge-4: try it and look. If no position clears both, refuse this and say so. The wings stay wider than the tunnel, which is the stencil's own size and not part of this finding."
json.dump(d,open(p,'w'),indent=1)
