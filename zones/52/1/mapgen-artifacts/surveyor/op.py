import json
p='out/trim.json';d=json.load(open(p))
g,c=d['trims']
g['ops'][0]={"op":"cut","above":1.5,"why":"tree crowns, bushes, thickets on the banks and the tops of the two watchtowers, over the open ground"}
g['ops'].insert(1,{"op":"keep","names":["goz_*"],"why":"the ground itself with its banks, and the signal tower on the north coast, which the game map draws"})
c['ops']=[{"op":"cut","above":3,"why":"the cave roofs"},
 {"op":"drop","names":["[!g]*","g[!o]*","go_*","goz_[!tj]*","goz_t[!n]*","goz_j[!i]*","goz_ji_*","goz_jisp_[!a]*"],"why":"all that is not a cave: the hills over them and the ground beside them, which the ground trim shows"}]
json.dump(d,open(p,'w'),indent=1)
