import json,re
src=open('mapgen-artifacts/w.py').read()
i=src.index('"coverage":{')+11; cov=json.JSONDecoder().raw_decode(src[i:])[0]
cov["S14"]="East Ronfaure gate closed between its piers; curved way, arrow and name gone. New: Southern San d'Oria in the door type, small and pale, outside the wall, clear of Eastgate, walls and grid lines. Its leader crosses one line, the street's edge (N-11 allows that), and its dot stands on open floor at (1458, 1271)."
cov["whole"]="Same ways, walls, lawns, stairs and landmarks as the original; the texture shows no new road, building or barrier. Floor of the data past the four gates is rightly left out. No exit arrows here. The only thing new since the last run is the name Southern San d'Oria at K-10/L-10; drawing.svg and decor.svg are the same files as then. The five labels the tool flags stand where the original has them. wall-17's two free ends meet the lawn edges of the manor's path. The 187 listed drops were sampled in the last run, on the same drawing, and none was a missing ledge; I did not sample them again."
d={"format":"remapster-review-delta/1",
"summary":"The way out to Southern San d'Oria in Eastgate now has its name, small and pale, with a leader to the spot. Walls, floors and decor are the same files as in the last run, and the map still matches its original but for what this zone lacks. No new findings.",
"remarks":{"decorator:ticket-2026-12-31":"followed"},
"coverage":cov,"new":[],
"changes":[{"id":"F001","status":"fixed","why":"The name stands at (1496, 1284) to (1609, 1339), type door, with a leader to (1458, 1271). It is clear of the word Eastgate and of every wall."}]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("No finding for a role; one low question for the editors.","The ticket's name, Southern San d'Oria, is on the map and F001 is fixed. No new finding. drawing.svg and decor.svg are the same files as in the last run; only the labels changed.")
r=r.replace("- Eastgate to Cavalry Way (K-10, K-9, L-9): by the covered way with the dashes, as on the original. Clear.","- Southern San d'Oria (threshold) through Eastgate to Cavalry Way (K-10, K-9, L-9): walked again. The leader's dot marks the spot and the closed wall does not read as a gate. Eastgate looks shut to the north-west at first sight; the data shows three passages under the raised walkway, dashed as F-07 asks and as on the original. Clear.")
r=r.replace("- Whether the way out to Southern San d'Oria should have a small name (N-02), or is a starting point without one. Raised as low, for the editors.","- The spot of the way out to Southern San d'Oria is set by hand and not exact, so the leader's dot is only as good as that.")
r=r.replace("I cropped the largest ones and those at M-5, L-7, G-8 and D-7, not all 187.","In the last run the largest ones and those at M-5, L-7, G-8 and D-7 were cropped, not all 187. The drawing is unchanged, so I did not repeat it.")
open('out/report.md','w').write(r)
