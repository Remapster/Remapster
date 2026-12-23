import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="All five findings of the first review are fixed, and the changes brought no new fault. The way through the Orastery to the half ring now shows on the gold. The exits and ten doors are open, and every name and landmark of the game's map is there. Nothing is left open."
json.dump(d,open(p,'w'),indent=1); print(len(d["coverage"]),len(d["changes"]),d["new"])
