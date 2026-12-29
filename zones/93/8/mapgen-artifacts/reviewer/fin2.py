import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The rock terrace at the east side of the big hall now has its ledge, from wall to wall and in the right place. Nothing else on the map changed, and I found no new fault. The three passages are open, and the halls, tunnels and pond follow the data and the game map."
d['changes']=[{"id":"F001","status":"fixed","why":"ledge-3 runs along the upper edge of the terrace, from the wall at (1061, 970) to the wall at (1062, 1001). The heights there fall from about 3.9 to 1.5 yalm at y 984, and the strip behind it is still floor. Whether it looks as on 93/18 cannot be seen from this folder."}]
json.dump(d,open(p,'w'),indent=1)
