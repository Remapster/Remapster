import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The gap in the fences that leads to the north-west of the South-West Island is now wide enough to be seen, and nothing else on the map changed. All ways are open and the seven pits are brown. Two low findings are left: the ends of short walls, for compose, and the name of one exit, for the editors."
d['remarks']={}; d['new']=[]
d['changes']=[
{"id":"F001","status":"open","why":"Nothing changed: square and tapered ends still stand side by side, such as wall-9's square foot at 854,887 under the tapered wall-8, and wall-30's square foot at 1597,1392. It is for compose."},
{"id":"F004","status":"open","why":"Nothing changed: no name stands at 1277,922. It waits for the editors' answer on whether a device like this counts as an exit with a name."},
{"id":"F005","status":"fixed","why":"wall-34 ends on wall-36 at 834,1070 and wall-65 at 832,1083, which leaves about 10 px of free floor. At normal size the way to F-8 and E-9 now looks open. It was a different point from F003, which asked for the missing fences and stays fixed."}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
i=r.index('## Routes')
head="""# Review r2 of map 16/0, Promyvion - Holla (regeneration)

The 16 cells of this review were looked at; only F-8 and G-8 had changed. F005 is fixed: the way to the north-west of the South-West Island now looks open. There is no new finding. F001 (low, for compose) and F004 (low, for the editors) stay open.

"""
b=r[i:]
k=b.index('- South-West Island, E-9 and F-8'); e=b.index('\n',k)
b=b[:k]+"- South-West Island, E-9 and F-8 to the yard at G-9: by the gap near 834,1077, now about 10 px wide and easy to see; cleared up."+b[e:]
open('out/report.md','w').write(head+b)
