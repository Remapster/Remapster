import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The eight gaps of F006 are now rounded bends along the measured rim, and two more of the same kind that the cartographer found are drawn as well. All ways beside them stay open, and the four remarks are still followed. Only two low points are left, both for the editors: the four western islands without geometry, and the home point and fount on land without floor."
d["remarks"]={}; d["new"]=[]
d["changes"]=[
{"id":"F006","status":"fixed","why":"All eight places go in to the rim of the L0 and L1 heights, within about 1 px, without floor and without rocks: J-8 (1228,1002), K-8 (1386,1011), (1460,1013) and (1449,1076), L-8 (1494,1013), L-9 (1496,1099) and (1481,1140), G-8 (905,1044). The two the cartographer added, G-9 (936,1194) and L-9 (1484,1110), follow the rim too. The joins of wall-7 and wall-8 are unchanged. It is no duplicate of F001, F002 or F004: those are the cleft round the plateau, the shelf in the bay and the floor of the small islands; only the boxes overlap."},
{"id":"F003","status":"open","why":"Nothing changed: the data still has no terrain at the four western islands, and wall-36 to wall-39 agree with the game map. The choice is the editors'."},
{"id":"F005","status":"open","why":"Nothing changed: home point (672,1036) and fount (428,1328) still lie in pale outlines without floor. Whether they belong to 29/2 is for the editors."}]
json.dump(d,open(p,'w'),indent=1)
q='out/report.md'; t=open(q).read()
i=t.index("## Routes"); j=t.index("## Unsure")
r=t[i:j]
def rep(a,b):
    global r
    assert a in r,a
    r=r.replace(a,b)
rep("- Coast all round: eight gaps raised (new finding).","- Coast all round, walked again in r1: the eight gaps of F006 and two more are bends now; the ways beside them, by G-8, G-9, J-8, K-8, L-8, L-9, are still wide open.")
open(q,'w').write("""# Review r1 of loop 3, Riverne - Site #B01 (29/1)

F006 is fixed: the eight gaps in the coast follow the measured rim, and the cartographer drew two more of the same kind. No new finding. F003 and F005 stay open for the editors, both of low severity.

"""+r+"""## Unsure

- **Bends left out.** At (917,1032), (1194,1013) and (1458,1067) the drawn edge is about 3 to 4 px off the rim. I let these stay as too small to read; W-07 strictly lets go only of nooks under 1.5 yalms.
- **Markers (F005)** and **the four western islands (F003):** nothing in this folder settles them.
- **Jump lines.** I have no jumps.json here, so I checked that the seven lines and the key are drawn and end on land, not that they are the right seven.
- **Pit fill round the plateau:** kept as settled before; no picture shows what one sees in it.
""")
