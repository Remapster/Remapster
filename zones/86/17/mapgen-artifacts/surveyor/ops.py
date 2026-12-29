import json
p='out/trim.json'; d=json.load(open(p))
H="hole high in the cave wall, 4 to 8 yalms over the cave floor: nobody can reach it and the game map does not draw it"
S="rock shelf on the cave wall, 4 to 5 yalms over the floor: nobody can reach it"
ops=[d['trims'][0]['ops'][0]]
def nf(b,h,w): ops.append({"op":"notfloor","box":b,"h":h,"why":w})
nf([258.6,213,261,217.4],[-6,1],H)
nf([266.6,214,269,218.2],[-6,1],H)
nf([259.4,230.2,261.6,234],[-6,1],H)
nf([263.4,229.4,266,232.4],[-6,1],H)
nf([267.2,230.6,269.6,235],[-6,1],H)
nf([289.6,230.4,293.6,234.8],[-6,2],H)
nf([293.6,234.8,298.4,238],[-6,2],H)
nf([277.8,242,282.2,245.4],[-6,2],H)
nf([282.6,245.2,286.2,249.6],[-6,2],H)
nf([287.8,258.8,291.2,261],[1,5],"hole in the cave wall over the pool, 3 to 4 yalms over its bed: the game map does not draw it")
nf([229.2,261,232.4,264.8],[-13.5,-10],"the same hole over the next pool")
nf([215.6,277.6,219,280.8],[-13.5,-10],"the same hole over the third pool")
nf([219.4,252.4,221.4,259.8],[-14.6,-12.9],S)
nf([252,274.6,256,276.6],[5.4,7],S)
nf([256,283.4,260,285.4],[5.4,7],S)
nf([267,226.2,269,228.2],[-9.2,-7.5],"top of a boulder standing on the cave floor")
d['trims'][0]['ops']=ops
json.dump(d,open(p,'w'),indent=1)
