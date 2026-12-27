import json
p='out/review-delta.json';d=json.load(open(p))
d['coverage'].update({
"S6":"the crag's landmark and name are gone and left no tone or line; only the two hillock arches stand on the open floor",
"S7":"the old tunnel mouth at K-5 is a closed round end, wall-t9bcac into wall-t6232e; nothing drawn behind it",
"S8":"the east bay is closed, wall-t496fc into wall-tdd6da, no gap; road-east ends short of it in the open, as in the original",
"S9":"bare paper east of the closed bay: the way east, its name and arrow are gone",
"S10":"the dead end south of H-12 ends in a closed round pocket, wall-t74210 into wall-t64e9f; its way in from the north is open"})
json.dump(d,open(p,'w'),indent=1)
