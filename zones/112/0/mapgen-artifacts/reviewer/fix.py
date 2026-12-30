import json,re
p='out/report.md';s=open(p).read()
s=re.sub(r"- lint: .*","- lint: all 36 loose ends are far cliffs, ledges that run out into a slope, or the step at (1002, 911); two of them, at (1337, 940) and (1344, 983), belong to F008 and its cliff.",s)
s=re.sub(r"- drops: .*","- drops: 57 beside walked floor with no line, all read in the list, not each looked at in a picture. The tall ones are the barricades and beams on the snow; most of the others are under 2 yalm, at the tips of the crevasses or at small stones.",s)
open(p,'w').write(s)
p='out/review-delta.json';d=json.load(open(p))
d['changes'][1]['why']="the cartographer has not run since; wall-t7e1b3 still passes behind the spur at (681, 883), and the height map has no floor at that spot, only gaps"
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
