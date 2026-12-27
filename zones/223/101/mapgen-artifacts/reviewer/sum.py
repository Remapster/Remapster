import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="A clean, simple plan of the lower deck: walls straight and joined, every way open, stairs faint, furniture in its place, no water round the ship. One point for the editors: the open top of the deck stairs looks like a way onto the landing, which it is not. Nothing for a role to change."
json.dump(d,open(p,'w'),indent=1)
