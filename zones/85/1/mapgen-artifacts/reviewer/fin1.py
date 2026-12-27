import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The hollow and the rock bank east of the abbey have their lines, and the three thin bank lines end at the shore wall. The map follows today's style guide. Left are a low blemish at the river's ends, for compose, and the editors' question on Devil's Finger."
d['changes']=[
{"id":"F007","status":"fixed","why":"ledge-75 goes round the hollow and is open to the west, ledge-76 follows the rock bank and stops short of the river's wall, so the ground behind stays open; both match the height map"},
{"id":"F008","status":"fixed","why":"seen close up, none of the three lines shows on the land side any more"},
{"id":"F009","status":"open","why":"nothing changed: the west and north ends are still cut off straight, the south end fades"},
{"id":"F002","status":"open","why":"nothing changed at the pillar; it still waits for the editors' word on the tongue of land"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
