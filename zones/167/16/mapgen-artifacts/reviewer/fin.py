import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is complete, every way is open, and walls, pits and stairs agree with the data and the game map. One thing is missing: the exit to West Ronfaure works one way only and has no red arrow at its mouth (E-09), which is what the ticket asks for."
d['changes']=[{"id":"F003","status":"accepted","why":"compose now has two tones: the way to West Ronfaure at 16 yalm, from about x 575, is a shade lighter than the main floor. The foot of the stairs down at -8 keeps the plain colour, but one step of tone is 15 yalm, so 8 yalm gives none. Its stairs are drawn, and that is enough."}]
json.dump(d,open(p,'w'),indent=1)
