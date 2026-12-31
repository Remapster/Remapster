import json
p='out/review-delta.json'
d=json.load(open(p))
d['summary']="The map shows the one connected floor of the ruins: five halls, the walkways between them and four broken ends, all closed where the ground ends. Walls, stairs, pillars and trees agree with the height map, the texture and the 3D view. No findings; whether the five halls nobody can reach are drawn pale is a choice for the editors."
json.dump(d,open(p,'w'),indent=1)
print(len(d['coverage']),d['new'],d['changes'],d['remarks'])
