import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The map shows a pond and the stream that leaves it to the south, with a closed shore and bamboo all round. Both wishes of the ticket are in it: the dark shore runs past the rock on the east bank without a break, and the title stands in the north-east corner, where the game has bare grass. One low blemish is left for compose: the stream's water runs on under the ruler without its banks."
d["remarks"]={"decorator:ticket-2026-12-31":"followed: rock-east is open on its east side with both ends on wall-1, its fill stops at the wall, and the shore is whole from y 1555 to 1611. The bamboo leaves the north-east corner free and the title stands there clear of it; the untrimmed texture map shows bare grass in most of that corner, and bamboo still closes the ring towards the pond, so the picture stays true"}
d["new"]=[]
d["changes"]=[
{"id":"F001","status":"fixed","why":"Seen at zoom 8: the outline of rock-east ends on wall-1 at both ends, rock-east-fill stops at the inner edge of the wall, and the dark shore runs past at full strength."},
{"id":"F002","status":"open","why":"Still so: below the frame (y 1984 to 2048) the fill of water.pond runs on without banks under the ruler and the letters I and J, and as a thin strip west to x 885. For compose or an editor to settle; it can be closed if S-05 means the ruler's strip too."},
{"id":"F003","status":"accepted","why":"The title is drawn now, at about x 1410 to 1968, y 79 to 212, clear of the bamboo, so want of room was the reason. There is still no compass, but N-12 asks for one only where it fits, and the title takes most of the one free corner."}]
json.dump(d,open(p,'w'),indent=1)
s=open('out/report.md').read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
r("All 39 cells were looked at; three findings, all low.","This is the review for the regeneration ticket. All 39 cells were looked at again. F001 is fixed, F003 is accepted (the title is there, a compass is not), F002 stays open for compose, low. Nothing new was raised.")
r("- eschan_portal_9 (H-8) to the three geas_fete_pop markers (H-7): open water all the way, no line across. Clear.","- eschan_portal_9 (K-11) to the three geas_fete_pop markers (J-5, F-5, F-8): open water all the way, no line across. Clear. The places are those of the brief and features.geojson.")
r("Raised: the shore line behind rock-east.","The shore line behind rock-east, raised as F001, is whole now.")
r("- decor-check: rock-east on wall-1. The decorator means it, but it hides the shore line; raised.","- decor-check: nothing to look at.\n- The gap for the title, against the untrimmed texture map: bare grass from about x 1495 eastward. West of that, up to about 145 px of bamboo is left out to make room. Bamboo still stands between the corner and the pond.")
r("and why title and compass are missing.","which is why F002 stays open.\n- Whether a compass would fit in what is left of the north-east corner. I did not find its size in the sandbox, and took its absence as want of room (N-12).\n- The handoffs floor-data-misses-pond and markers-on-water give other places for the portal and the markers, such as (1144, 1040) for the portal, than the brief, which has (1396, 1384). Both lie on the water, so the drawing is the same either way, but one of them is wrong.")
r("but it was not measured.","but it was not measured. No 3D picture was made in this review; that is from the last one.")
open('out/report.md','w').write(s)
