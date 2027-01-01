import json
p="out/handoff.json"; d=json.load(open(p,encoding="utf-8"))
for e in d:
    if e["id"]=="terrace-drop":
        e["text"]="The terrace lies 4.5 yalms under the hall. Nobody gets there: an unseen wall stands on the edge, tried in the game. So its outer wall (wall-tb9d71) is pale on purpose, by ticket-2026-12-31 and F-03. The ledge with the rounded balcony, the walls of the hall and the terrace floor stay at full strength; the game map has no line at the ledge. No arrow belongs here. The marker map_to_a stands on the balcony, which is part of the hall."
    if e["id"]=="terrace-columns":
        e["text"]="The two small closed outlines on the terrace are thick round columns, solid and with no floor inside. They are no holes and get no mark (F005). They keep full lines, as ticket-2026-12-31 asks for pale lines on the outer walls only. If the other maps of the zone have them pale, wall-t22a7d and wall-t64252 need the same mark here."
open(p,"w",encoding="utf-8").write(json.dumps(d,indent=1,ensure_ascii=False)+"\n")
p="out/report.md"; r=open(p,encoding="utf-8").read()
q="- How people get between the hall and the terrace: the data shows no stairs or ramp.\n"
assert q in r
r=r.replace(q,"")
r+="""
## Run of 2027-01-01, round r0
- ticket-2026-12-31, followed: the outer wall of the low terrace (wall-tb9d71, one line from the west end of the ledge round the arc to the east end) has data-unreached="1" and shows pale in the preview. Nothing else in the drawing changed: the ledge, the walls of the hall and the floor are as they were, and there is no arrow.
- The question how people get between the hall and the terrace is settled: they do not.
- Handoff: the terrace entry gives the new reason, and the old note about an arrow is gone.

Unsure:
- The two columns on the terrace keep full lines, as the remark names the outer walls only. F-03 by itself would make them pale too. This sandbox does not show the other maps, so whether they look alike there is for the zone review.
- Where the pale wall meets the ledge, compose leaves a dark end of about 1 px at (971, 1118) and (1077, 1118). It comes from compose's join, not from the drawing, and shows only when zoomed in.
"""
open(p,"w",encoding="utf-8").write(r)
