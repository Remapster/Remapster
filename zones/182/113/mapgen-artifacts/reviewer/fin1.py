import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The arena reads at once: three terraces joined by two open ramps, a closed rim that follows the data, four broken stairs and the fountain. The eight trees are broadleaf now, as in the game, and stand clear of the walls and of each other. Nothing is left open."
d['changes']=[{"id":"F001","status":"fixed","why":"All eight trees are rm-tree now. Their feet stand on or at the edge of the earth patches, tree-low-1 is clear of the bay's corner, and the crowns of tree-high-1 and tree-high-2 stay apart."}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
r=r.replace("# Review r0, map","# Review r1, map")
a=r.index("One finding, for"); b=r.index("## Routes")
r=r[:a]+"The one finding of r0, F001, is fixed: the eight trees are broadleaf now. Nothing new. Walls, floor, ramps, stairs and fountain are as they were in r0, where they held against the texture, the heights and the walkable floor.\n\n"+r[b:]
r=r.replace("Raised: the kind of the trees.","Raised in r0: the kind of the trees (F001). Walked again in r1: fixed, and the new crowns close no way.")
i=r.index("- The severity of the trees"); j=r.index("- Two shrubs"); r=r[:i]+r[j:]
open('out/report.md','w').write(r)
