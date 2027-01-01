import json
p='out/review-delta.json';d=json.load(open(p))
d['changes']=[{"id":"F007","status":"fixed","why":"wall-3 now runs across the neck at the boulders, 380,1017 to 381,1031, at full strength and joined on both sides; wall-965 round the ground west of it is paler and the floor there stayed"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
p='out/report.md';s=open(p).read()
a=s.index('# Review r0');b=s.index('The ticket:')
s=s[:a]+"""# Review r1 of 89/0, Grauberg [S]

The 8 cells of this review looked at, after all 91 in r0. F007 is fixed: a wall closes the neck west of Skyrend at the boulders, and the ground behind it has paler lines. Nothing else changed on the map, and there is nothing new to raise.

"""+s[b:]
s=s.replace("Open to Skyrend; raised the neck west of it.","Open to Skyrend; the neck west of it is now closed at the boulders (F007).")
open(p,'w').write(s)
