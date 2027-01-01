import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map shows the round chamber with its eight pillars, both tunnels, the gate and the hall, true to the texture and height maps. The way from Den of Rancor to the chamber is open and easy to follow, and the one exit has its arrow and name. Nothing to fix."
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
