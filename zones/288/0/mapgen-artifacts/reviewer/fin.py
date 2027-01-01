import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map is clean and reads well. The whole edge now stands at the foot of the bank, every way is still open, and the name Qufim Island has its slanted leader to the teleport. Nothing new to raise."
d['remarks']={"cartographer:ticket-2026-12-31":"followed","decorator:ticket-2026-12-31":"followed"}
d['new']=[]
d['changes']=[{"id":"F005","status":"fixed","why":"A thin slanted leader runs from (674, 1286), just above the name, to the teleport at (717, 1235). It crosses only wall-2, ends on the floor and passes west of the tunnel's dashed side, so the name no longer reads as the tunnel's goal."}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
routes=r[r.index('## Routes'):r.index('## What I am unsure of')]
for a,b in [("Open; raised the name Qufim Island there, which reads as the tunnel's goal; the","Open; the leader of Qufim Island now ends at the teleport and keeps clear of the tunnel, so F005 is fixed; the"),
 ("pond-40 leaves about 2 px of floor on its east side","about 3 px of floor or more is drawn on each side of pond-40"),
 ("pond-41 leaves about 2 px of floor on its south side","about 3 px of floor is drawn on each side of pond-41"),
 ("in the narrow way pond-42 leaves about 2 px of floor on its south side","the narrow way shows floor beside pond-42 and on both sides of the crowns over it")]:
    assert a in routes,a
    routes=routes.replace(a,b)
open('out/report.md','w').write("""# Review r0, Escha - Zi'Tah (288/0), run for ticket #1733

Both halves of the remark `ticket-2026-12-31` are followed. Qufim Island has its thin slanted leader, so F005 is fixed. The whole edge moved in, mostly by 5 to 10 px, to the foot of the bank. I raised nothing new.

I compared the new edge with the height map in F-5, H-11, I-11, K-9 to L-10 and J-12 to K-13: the line follows the steep step there. I also measured the drawn floor against `reachable.geojson` by script, for the whole map. About 12 % of the drawn floor is now outside it; the ticket speaks of a quarter before. What is left is narrow, or a small bay, such as those that hold a marker. Of the reached floor, less than 1 % is not drawn, nearly all of it at the ponds.

"""+routes+"""## What I am unsure of, for the editors

- **Crowns over the narrow way in H-11 and I-11.** The way is narrower since the edge moved in, and the crowns of tree-15, tree-16 and tree-17 each hide a piece of it, tree-15 right at its west mouth. Floor shows on both sides of each, and the game map has the same trees there, so I raised nothing. If it reads as shut to you, smaller trees would help.
- **The three small ponds** (pond-40 in F-8, pond-41 in G-9, pond-42 in H-11). Each sits in the middle of a narrow way. The floor beside them is drawn wider than in the data in places, so that the way reads open. Whether people walk round the water or wade through it would have to be tried in the game.
- **Three markers on the bank.** By the cartographer's handoff `markers-on-bank`, eschan_portal_1 at (715, 1204) and the pops at (1295, 1600) and (1418, 1475) stand at or just past the foot of the bank. The floor has a small bay at each. Are these places exact?
- **The drops.** `finish` lists 801 drops without a line beside walked floor, 56 of them with a line just off. I did not check them one by one. In the height maps I looked at, they are roots, crystals and the slopes of the bank.
- **The edge of the game map's floor colour** reaches about 5 to 10 px farther out than ours now. That follows from the remark.
""")
