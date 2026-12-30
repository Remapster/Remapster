import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="Both findings are fixed: the tomb tunnel in the south-east shows only its red arrow out, with its name right below, and the trail road.4 is free of tree crowns. Nothing new is wrong and nothing is open. The map agrees with the data and the game map."
d["changes"]=[{"id":"F006","status":"fixed","why":"The brown arrow is gone and the red one, ledge-58 and the dashed sides are as they were. The name stands with its top at y 1504, some 16 px under the tunnel's end, so it needs no leader."},
{"id":"F007","status":"fixed","why":"Measured again on the finished map: trees 7, 11, 15 and 40 have no px on road.4 any more, and with tree.41 they keep clear of walls, river and each other."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
def s(a,b):
    global r
    assert a in r,a
    r=r.replace(a,b)
s("# Review r0 of","# Review r1 of")
i=r.index("The three changed"); j=r.index("## Unsure")
r=r[:i]+"F006 and F007 are fixed, there are no new findings and nothing is open. The three changed remarks are carried out, but for the brown arrow of the tomb tunnel (see below).\n\n"+r[j:]
s("I took the editor's rule as the one that counts and raised it. An editor who wants the arrow should say so in the feedback.","I took the editor's rule as the one that counts, and the decorator took the arrow off and moved the name up to the tunnel. An editor who wants the arrow back should say so in the feedback.")
s("the ledge and red arrow read as a way out only; the brown arrow says otherwise, raised.","the ledge and red arrow read as a way out only, and the name below says from where. Walked again in r1.")
s("Open; trees 7, 11, 15 and 40 lie on the trail, raised.","Open; the trail is free of trees since r1.")
open('out/report.md','w').write(r)
