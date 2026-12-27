import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The hall below the south balcony now steps back with paler lines, and nothing else changed. All ways and the 27 doors are open, walls join, and no finding is left."
d['changes']=[{"id":"F001","status":"fixed","why":"floor-15 and the hall's own line, wall-114, are marked as not reached and show paler; the hall above, the round cells and the balcony's edge keep full lines, and the split lines meet without a gap"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
r=r.replace("# Review r0, map 34/16\n\nOne finding, for the cartographer: the hall below the south balcony has no way in and should have paler lines (F-03).","# Review r1, map 34/16\n\nF001 is fixed: the hall below the south balcony has paler lines (F-03). There is no new finding, and none is open.")
r=r.replace("I took it as not reachable, as","The hall is drawn as not reachable, as")
open('out/report.md','w').write(r)
