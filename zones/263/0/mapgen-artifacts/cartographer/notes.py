import json
p='out/handoff.json'; h=json.load(open(p))
new=[{"id":"arena-closed","for":["decorator","reviewer"],"meant":True,"applies_to":{"box":[590,1112,674,1188]},
"text":"The way into the arena of Yumcax is closed on purpose by two natural walls, wall-52 at (688,1165) and wall-53 at (673,1180), as the remark arena-closed asks: unseen boxes stop people there, and players enter with a key item. The arena stays at full strength, without data-unreached, and is open to the way up to wall-53. No arrow and no exit at either line."},
{"id":"arena-closed-between","for":["decorator","reviewer"],"meant":True,"applies_to":{"box":[672,1164,700,1194]},
"text":"The piece of the way between wall-52 and wall-53 is cut off on both sides on purpose (remark arena-closed). Its floor and walls stay at full strength."}]
json.dump(new+[e for e in h if e['id'] not in('arena-closed','arena-closed-between')],open(p,'w'),indent=2,ensure_ascii=False)
p='out/report.md'; s=open(p).read()
s=s.replace("No remarks and no findings were open.\n","""One remark was new, no findings were open. Everything else in the drawing is as it was.

## Remarks
- **arena-closed**: done. Two natural walls close the way into the arena of Yumcax: wall-52 from (684,1165) to (692,1165) and wall-53 from (673,1175) to (673,1186). Both end on wall-1; the preview shows no gap. The arena, its floor and the piece between the lines are unchanged and at full strength. No arrow, no exit.
""")
s=s.replace("reach: both exits reachable, no island.","reach: both exits reachable. The arena and the piece of way before it are cut off on purpose (arena-closed); the handoff marks both as meant.")
s=s.replace("- drops: what","- stops.geojson: the longer lines lie along walls already drawn, or round a stump or root at (1016,768) and (1275,964). The unseen walls 0.3 yalm long were not looked at one by one. None got a line.\n- drops: 161 short ones have no line, the tallest 3.7 yalms; the list was not gone through again this round. By the last run's check, what")
s=s.replace("(`scratch/build.py`)","(`build.py`, of the run of 2026-12-28)")
open(p,'w').write(s)
