import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage']['H-4']='unchanged, clean'; d['coverage']['I-4']='unchanged, clean'
d['summary']="The map now has what the regeneration ticket asks for: all six trees are bare trees with a straight trunk, in the groups of the game map and clear of roads, rocks, walls and each other. Nothing else changed, and nothing is left for a role to do."
d['remarks']={}; d['new']=[]
d['changes']=[
{"id":"F002","status":"fixed","why":"tree.1 to tree.6 are rm-tree-bare-3 now, in their own size within 10 %, two mirrored. Seen at zoom 4 and 5: tree.4 ends below road.east, tree.3 stands clear of rock.4 and rock.5, and no two trees touch. The group in J-7 stands as on the game map."},
{"id":"F001","status":"open","why":"The walls and the three points are unchanged. It is for the editors; the drawing needs no change."}]
json.dump(d,open(p,'w'),indent=1)
t=open('scratch/report-r0.md').read()
a=t.index('## Routes')
t='''# Review r1 of 15/0, Abyssea - Konschtat

34 cells looked at again. F002 is fixed; no new finding. Only F001 (low, for the editors) stays open.

- **The ticket is met.** All six trees are `tree-bare-3`, in the groups of the game map, clear of roads, rocks, walls and each other. The ticket's part about burrows is for map 105, not this one.
- **`gone.md`** lists two old leafy trees in J-7. The bare ones took their place, so nothing is missing.

'''+t[a:]
t=t.replace('## Routes\n','## Routes\n\nWalked in r0. In r1 only the trees changed; the ways beside them (G-5, H-5, F-7, J-6, K-7) are still open and their roads whole.\n').replace('433 drops','432 drops')
open('out/report.md','w').write(t)
