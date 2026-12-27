import json
p='out/review-delta.json'
d=json.load(open(p))
d['summary']="The map shows every hall, corridor, cell, fountain and pit of the game map in its true place, with all five exits and the three ways to other maps open. Walls join, the labels are clear, and the drops without a line are fountain rims, ribs along the corridors or pits under floor that people walk on. No findings."
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
print(len(d['coverage']),d['new'],d['changes'],d['remarks'])
