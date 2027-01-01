import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The ring of four platforms and its walkways is complete, joined and easy to follow. The three large sand patches now have the colour of natural ground and read as ground, not as holes. Nothing is left to change."
d['remarks']={"cartographer:ticket-2026-12-31":"followed"}
d['new']=[]
d['changes']=[{"id":"F001","status":"fixed","why":"floor-2, floor-3 and floor-4 are natural floor, follow the sand of the texture with an uneven edge and have no wall line on the paving side. With the trees and bushes on them they read as ground in the finished map, floor-2 too. floor-4 is fainter, as its platform is the high one and lighter (H-01), but it shows. The small patches and strips stay laid floor, as the finding allowed."}]
json.dump(d,open(p,'w'),indent=1)
p='out/report.md';s=open(p).read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
r("One low finding, for the cartographer: the sand patches have the colour of laid floor (E-6, F-6, G-6, E-10).",
"No new finding. F001 is fixed and the remark ticket-2026-12-31 is followed: the sand at (619, 776), (835, 750) and (625, 1262) is natural floor with an uneven edge and no wall line on the paving side. In the finished map the three patches read as ground, not as holes.")
i=s.index("- Drops: 43 lines"); j=s.index("\n",i)
s=s[:i]+"- Drops: none beside walked floor without a line."+s[j:]
r("- The sand: my mock-up was rough, traced by eye and not made by compose.",
"- The sand near (625, 1262), floor-4: its tone is close to the paving round it, as the high platform is lighter. It shows, but it is the faintest of the three. floor-2 is nearly the colour of the land outside; its trees and bush make it ground.\n- I did not compare with the sister arenas 182/103 and 182/110: they are not in this folder.")
r("The data has flat floor under it and no unseen wall round it, so I agree","It is plain to see there, with small trees on it. The data has flat floor under it and no unseen wall round it, so I agree")
open(p,'w').write(s)
