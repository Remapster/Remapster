import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The three faults of the ticket are gone: the tunnel mouth into the south hall is free, every log bridge has its edge towards the hall, and both one-way arrows stand clear of the walls. All six ways past the passages look alike again, and the mound in the middle hall reads as rock. Nothing is left to fix."
def c(i,w): return {"id":i,"status":"fixed","why":w}
d['changes']=[
c("F004","All six ways past the passages have dashed sides again, also those of floor-3, floor-6 and floor-7."),
c("F008","tree-3 is left out. The mouth between (1018, 1144) and (1030, 1144) and the ground before it are free. The reason for not moving it is good: a clear spot is about 20 px from the trunk."),
c("F009","ledge-134 to ledge-165 close all 32 bridges towards the hall and join the ledges on both sides without a gap. The ways along the bridges stay open. No duplicate of F003: that one was about bridges that were missing, this one about their edge."),
c("F010","Both arrows are smaller and cross their ledge with the head whole on the low ground; at zoom 12 there is free floor between each arrow and every wall. No duplicate of F001: that one asked for a small move of drop-west at the old size, this one for a smaller size of both."),
c("F011","Inside ledge-27 is bare paper, and the lines are as they were. No duplicate of F003, which is about the log bridges."),
]
d['new']=[]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
i=r.index('## Routes'); routes=r[i:r.index('## Looked at and right')]
for a,b in [("raised the size of drop-west","drop-west is clear now"),("raised the size of drop-east","drop-east is clear now"),
 ("Open at all mouths; raised the mound","Open at all mouths; the mound reads as rock now"),
 ("Open in the data, looks blocked by tree-3 (F008)","Open, and looks open now that tree-3 is gone"),
 ("Open; raised its solid sides (F004)","Open; its sides are dashed again")]:
    assert a in routes,a
    routes=routes.replace(a,b)
open('out/report.md','w').write("""# Report, review r1 of map 66/8, regeneration ticket

All 25 cells were looked at again. The three faults of the ticket are fixed (F008, F009, F010), and so are F004 and F011. No new finding, and none is open.

"""+routes+"""## Looked at and right

- lint's gaps at the bridges are gone. The 12 loose ends left are the sides of the ramps and the short banks of the handoff.
- Door `_jup` belongs to the barred jar and needs no opening. The drop at (1157, 819) is the jar too.
- The drop at (1280, 1157) is a small object on the floor.
- The islands reach lists are the terraces of the middle hall, as the handoff says.

## Unsure

- The other maps of the zone are not in this folder, so nobody in this run compared the new bridge lines with those on 66/4.
- Three passages had gone back to solid sides before this run, and nobody knows why. The cartographer says compose would leave them solid, as the brief's list of doors lacks their gates, so data-covered is set by hand. It may happen again in a later run.
- The terraces of the middle hall cannot be reached by the data, but keep their floor, as they match the walked ones of the other halls. By the letter of F-05 they could be bare paper; an editor may want to say.
- The south hall is now the only side hall without a tree, though a trunk stands there.
""")
