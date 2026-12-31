import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="All five teleporter platforms now have the stencil teleporter-aht-urhgan, upright, 20 px and on their true middles, and the old squares and rings are gone. Halls, corridors, stairs and middle room match the data and the game map, and the earlier remarks still hold. Only the four tiny dark ends on the pale walls (F003, compose) are left."
d["remarks"]={"decorator:platform-stencil":"followed"}
d["new"]=[]
d["changes"]=[{"id":"F003","status":"open","why":"Looked at (843, 833) at zoom 16: the last 1.7 px of wall-18 above the ledge are still at full strength, and small dark dots show at all four ends at zoom 1. compose ran again, but the stubs are as before. It stays a blemish."}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
i=r.index("## Routes"); j=r.index("## Unsure of")
new="""# Review r0 for regeneration ticket #798, map 73/2

The change the ticket is for is there. The remark `platform-stencil` is followed: the five teleporter platforms in G-7, I-7, G-9, I-9 and H-8 are the stencil `teleporter-aht-urhgan`, upright, 20 px, on the middles the remark gives. The ten old shapes are gone. Beside the texture at G-7 the stencil has the size and place of the platform with the disc.

The remarks of the last run still hold: no red arrows at the north halls, pale outer walls at the curved ends, ledges at full strength.

No new finding. F003 (low, compose), the dark stub at each end of the two pale walls, is still there and stays open.

"""
uns="""## Unsure of

- `START.md` says there are no open findings, but `findings.json` has F003 as open. I looked at it again and gave it its word.
- The wider gold plate round the platforms of the four halls, about 28 px, no longer has a line. The remark asks to take out the old squares, so I raised nothing.
"""+r[j+len("## Unsure of\n\n"):]
open('out/report.md','w').write(new+r[i:j]+uns)
