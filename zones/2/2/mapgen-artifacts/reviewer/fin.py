import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The river now follows the game map on both shores, and the light strip on the east bank is gone; the landing, its dock and the ways are as they were and right. No findings. The bends left in the east shore are the game map's own. Whether the river meets map 2/1 has to be checked with both maps side by side."
d['remarks']={"cartographer:river-course":"followed","decorator:river-course-water":"followed"}
d['coverage']["I-10"]="the west bank's back runs on light toward 2/1, clean"
d['coverage']["J-10"]="the bank and the water fade out at y 1240 with no line across; the east shore at x 1329 agrees with the 3D view of the zone; the two free ends lint lists are this open end"
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
