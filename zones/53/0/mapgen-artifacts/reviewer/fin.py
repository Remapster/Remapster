import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The town reads clearly and agrees with the data and the game map. Both passages to the pier are open, the parapets beside the two flights stand, and a plain box of crates has taken the place of the slanted awning. Only a small blemish at the bends of the ways past the exits is left, which is for compose."
d['changes']=[
{"id":"F001","status":"fixed","why":"rope.5 and rope.6 are gone; the four signgate pieces stand only at the posts, with 12 px open between them in the west and 16 px in the east"},
{"id":"F002","status":"fixed","why":"wall-t30bee now reaches (922,787) and wall-t79d97 (998,877), where the parapets end in the data; the top of each flight is open"},
{"id":"F003","status":"fixed","why":"the awning is gone; crates.north is a plain box where the crates stand, and it touches no wall line"},
{"id":"F004","status":"open","why":"the turned dash is still at the inner corner of all three ways, in H-5, F-7 and I-8; compose has not changed it"}]
json.dump(d,open(p,'w'),indent=1)
