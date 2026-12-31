import json
p='out/review-delta.json';d=json.load(open(p))
d['new'].append({"role":"compose","cell":"F-6/d1","box":[786,701,894,811],"ids":["wall-2","wall-3","wall-4","wall-5"],"severity":"low","category":"design","title":"the open ends of the ruin's four walls are cut off square","text":"The outer ends of wall-2, wall-3, wall-4 and wall-5, at (790,705), (890,705), (790,807) and (890,807), keep their full 3 px and end square, as a crop of the finished map at zoom 8 shows. W-10 wants a short built wall of a ruin to taper over its last quarter to half its width at a free end. The lines in drawing.svg are plain and right, so nothing is to change there; the ends that meet the pillars are right too. Also in: G-6."})
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
