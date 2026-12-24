import json
p='out/trim.json';d=json.load(open(p))
c=lambda b,w:{"op":"cut","above":3,"box":b,"why":w}
m="rock roof of the tunnel to the Maze of Shakrami, a covered way people walk"
w="rock roof of the small tunnel at the west end, floor people reach"
g="upper body of the Crag of Mea and its warp shelters: they overhang floor people walk on"
d["trims"][0]["ops"]=[c([348,134,360,147],m),c([345,145.8,348,150.2],m+": its mouth under the cliff"),
c([153,171.5,163,177],w),c([163,169,167,174.5],w+": its mouth under the cliff"),
c([271,162,313,201],g),c([286,146,298,162],"the crag's long north arm and the posts beside it: they overhang floor people walk on")]
json.dump(d,open(p,"w"),indent=1)
