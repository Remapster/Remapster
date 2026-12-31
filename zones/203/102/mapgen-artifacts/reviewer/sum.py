import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The corridor from Fei'Yin and the round arena lie on the data's walls, the only exit is open and named, and the rim is closed. The paving reads as laid floor, not as a wall or step. No fault found."
json.dump(d,open(p,'w'),indent=1)
