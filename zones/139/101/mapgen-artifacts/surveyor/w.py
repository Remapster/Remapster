import json
W="top of the outer hills; steep on every side, no way up from the valley, the cave or the arena"
ops=[{"op":"cut","above":3,"why":"the hill over the entrance cave, and the spires and horns of rock over the arena"},
{"op":"keep","box":[216,250,256,300],"h":[21,28.5],"why":"the raised way into the arena between the two spires: players walk over it; the ground under it is only the hillside it stands on"},
{"op":"notfloor","box":[100,125,262,386],"h":[32,90],"why":W+"; also the tops of the arena's spires"},
{"op":"notfloor","box":[262,170,352,386],"h":[20.5,60],"why":"top of the hill in the middle, and of the outer hills in the south: cliffs all round"},
{"op":"notfloor","box":[225,125,352,170],"h":[10,60],"why":W},
{"op":"notfloor","box":[352,140,410,350],"h":[12,46],"why":W},
{"op":"notfloor","box":[185,172,213,187],"h":[26,31],"why":"hillside over the cave, behind the arena's rocks"}]
json.dump({"format":"remapster-trim/2","trims":[{"name":"arena","why":"everything on one picture: the entrance cave, the valley that climbs round the hill, and the arena at its end","target":[{"source":"main","level":0}],"ops":ops}]},open('out/trim.json','w'),indent=1)
