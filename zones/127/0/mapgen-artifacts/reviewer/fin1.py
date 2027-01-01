import json
json.dump({"format":"remapster-review-delta/1",
"summary":"The map itself has not changed since r0: both wishes of the ticket are in it, and every way is open. Akaden's two new remarks on the crystals are not in it yet: all four are still smooth filled outlines, where chains of links are wanted, and the two halls have no wall line of their own under them. The dashed sides past the exit are still there too.",
"remarks":{
"cartographer:crystal-chain-walls":"not followed yet: the cartographer has not run since it came; drawing.svg has no chain-wall-1 or chain-wall-2, and the hall walls still end open under the old shapes (raised)",
"decorator:crystal-chains":"not followed yet: the decorator has not run since it came; all four old shapes are still there and no line has data-chain (raised)"},
"coverage":{"M-9":"unchanged: exit open, name and arrow clear of all lines; the sides of floor-5 are still dashed though it is a cave (F006)"},
"new":[
{"role":"decorator","cell":"H-8/b2","box":[456,836,1398,1160],"ids":["crystal-west-hall","crystal-east-hall","crystal-north-west","crystal-north-east"],"severity":"medium","category":"wrong",
"title":"The four crystal chains are drawn as smooth filled outlines",
"text":"crystal-west-hall, crystal-east-hall, crystal-north-west and crystal-north-east are each one closed smooth shape with a paper fill. The remark decorator:crystal-chains says that they are crystal chains, and L-06 says that a chain is never one smooth outline. The 3D view from 1290,1200 to the north shows the white humps with low necks between them. Right: these four shapes go, and each ridge is one open line on decorations with class rm-s-detail and data-chain=\"crystal-chain\", along the courses the remark gives: 970,985 to 1130,1097; 1242,1135 over 1300,1148 to 1370,1135; 458,870 to 549,850; 675,846 to 800,846. In the two halls it lies exactly on the cartographer's chain-wall-1 and chain-wall-2. No gap is left at the ends of wall-5 to wall-9. In the texture map the north-west ridge shows farther out, in pieces from about x 441 to x 567, and it sags to about 507,868; the north-east one sags to about 736,855. So check the ends and the sag there against the remark's \"about\". Also in: G-8, I-8, I-9, J-9, K-9, D-7, E-7, F-7."},
{"role":"cartographer","cell":"H-8/b2","box":[960,980,1376,1160],"ids":["wall-1","wall-2","wall-3","wall-t12180","wall-tee0e1","ledge-t0d5c0","floor-1"],"severity":"medium","category":"missing",
"title":"No wall line closes the two halls under the crystal chains",
"text":"The remark cartographer:crystal-chain-walls asks for one thin natural wall on the middle line of each hall crystal, and the drawing has neither. Only the outlines of crystal-west-hall and crystal-east-hall close the halls now, and those go (the decorator's finding on the same spot). Then the walls end in the open: wall-1 at 970,998, wall-t12180 at 1121,1106 and 1254,1144, wall-tee0e1 at 1369,1145, and the boulder ledge-t0d5c0 at 1005,1030 and 1012,1039, where a straight floor edge would show as well. Right: chain-wall-1 from about 970,985 to 1130,1097 and chain-wall-2 from about 1242,1135 over 1300,1148 to 1370,1135, as rm-s-wall. All the ends named here run on to these lines with no gap, and so do the pale wall-2 (992,997 and 1058,1043) and wall-3 (1264,1132 and 1356,1128) from behind. The edge of floor-1 and its hole for the boulder follow, so that no bare straight edge shows. The handoffs crystal-foot-open, crystal-foot-open-east and boulder-at-crystal need the new state. Also in: G-8, I-8, I-9, J-9, K-9."}],
"changes":[{"id":"F006","status":"open","why":"nobody has worked on it yet and the map is unchanged: both sides of floor-5 are still dashed from x 1603 to about x 1640"}]},
open('out/review-delta.json','w'),indent=1,ensure_ascii=False)
p='out/report.md';s=open(p).read()
i=s.index('## Routes')
s="""# Review r1, map 127/0 (Behemoth's Dominion)

No role has run since r0 and the map is the same. Akaden's two new remarks on the crystals (crystal-chain-walls, crystal-chains) are not in it yet: two findings, both medium, one for the decorator and one for the cartographer. F006, the dashed sides past the exit, stays open. F004 and F005 were fixed in r0. This review looked at M-9 and the four crystals; the other cells and the routes are from r0.

"""+s[i:]
a=s.index('- In 3D the walls of crystal');b=s.index('- The arrow starts')
s=s[:a]+"""- Crystals: r0 raised nothing on their shape, as the remarks of that time asked for bands. Akaden's remarks settle it: they are chains.
- The north-west ridge shows in the texture map from about x 441 to x 567, longer than the remark's 458 to 549. The remark says "about"; the decorator has to look at the ends.
"""+s[b:]
s=s.replace("ten lie under or at the edge of the two hall crystals, which close them.","ten lie under or at the edge of the two hall crystals, which close them for now; with the chains they need the new wall lines (raised in r1).")
s=s.replace("as its handoff says.\n","as its handoff says; it goes with the chains.\n")
open(p,'w').write(s)
