import json
p='out/review-delta.json';d=json.load(open(p))
d["coverage"].update({"E-9":"Only the pale free-standing platform, as on the original.","E-10":"Only the outer ring, unchanged.","F-10":"The pale platform's south end, unchanged; the new name does not reach it."})
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
