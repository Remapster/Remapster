import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map has the eight bay spires the ticket asked for, each at its true corner, with no bay wall broken and no floor covered. The way from the conflux terrace at J-5 to the highest terrace at J-11 can be followed without a doubt, and the five broken ends are closed. Nothing new to raise."
d['remarks']={"decorator:ticket-2026-12-31":"followed"}
d['changes']=[{"id":"F001","status":"fixed","why":"All eight squares are in map.svg with the paper colour inside, on the outer part of the feet the texture map shows at F-5, G-5, F-9, G-9, F-11, G-11, J-10 and K-10. Each ends at the corner of its bay, so the floor is free and the wall unbroken. 13 px instead of the full 19 px is what the finding asked for."}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
def s(a,b):
    global r
    assert a in r,a
    r=r.replace(a,b)
s("One low finding: the eight spires at the corners of the four bays are missing. Nothing that would send a player wrong.","Regeneration ticket of 2026-12-31: the eight spires at the corners of the four bays are now drawn, and F001 is fixed. No new finding.")
s("Raised: their corner spires are missing.","Their corner spires are now drawn (F001 fixed) and do not read as openings or rooms.")
s("- There is no game map, so landmarks were compared with the 3D view.","- drops also lists two spots of 1.3 yalm at the fountain, (876, 1254) and (794, 1336): the rim of the basin itself, which is drawn as a landmark.\n- There is no game map. The new spires were compared with the texture map; the other landmarks were compared with the 3D view in the review of 2026-12-31, and no 3D view was opened this time.")
s("## Unsure\n","## Unsure\n\n- The bay spires are plain squares and the rim spires kites, so a player may not see that both are spires. Both follow their feet in the texture map, so it is not raised.")
open('out/report.md','w').write(r)
