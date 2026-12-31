import json
p='out/review-delta.json';d=json.load(open(p))
d["summary"]="The map is clean and easy to read: lift and entrance hall, the ring of ramps, the middle way and the chamber with its two ponds all follow the data, and every way is open. No faults found. Two questions stay for the editors: where the lift leads, and whether the carved wall in the chamber is a way to the Audience Chamber."
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
