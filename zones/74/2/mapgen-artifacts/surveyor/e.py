import json
p='out/trim.json';d=json.load(open(p));o=d['trims'][0]['ops']
o[1:2]=[{"op":"scenery","box":[193,326,318,370],"h":[-60,45],"why":"the towers and rock faces in the void south of the arcades: a backdrop seen through the arches, no way leads there and the game map leaves them out"},
{"op":"drop","names":["ar_kaite00","ar_kaite01","ar_tou00","ar_tou02"],"why":"the same backdrop by name, so that the north ends of the rock faces beside the arcades go too"},
{"op":"notfloor","names":["ar_kaite00"],"why":"the rock faces beside the arcades: steep backdrop out of reach"}]
json.dump(d,open(p,'w'),indent=1)
