import json
p='out/handoff.json'; h=json.load(open(p,encoding='utf-8'))
for e in h:
    if e['id']=='chasm-shelves-left-out':
        e['text']="The pale ice north of the chasm west of about 776,671, the bank above y 672, and the ice south of the chasm are steep, and nobody gets onto them. They are left as bare land with no outline of their own; the pit's line is their edge. The narrow shelf from the hall to 776,674 is not meant: it is drawn as floor, see hall-shelf-unreached."
        e['applies_to']['box']=[640,604,846,824]
    if e['id']=='unseen-wall-hall':
        e['text']+=" The same goes for the shelf that leads on from that corner, see hall-shelf-unreached."
h.append({"id":"hall-shelf-unreached","for":["decorator","reviewer"],"meant":True,
 "applies_to":{"box":[763,672,846,747]},
 "text":"The ice of the hall goes on here as a narrow shelf north of the pit. It is drawn as floor that nobody is known to reach (F-03), open to the hall, because the height map has no face between them. Only its rock side, wall-4, is pale. Its other side is the line of the pit, wall-3, which stays at full strength: a pit needs one closed line, and the same line is the edge of the hall. No arrow or name belongs here."})
json.dump(h,open(p,'w',encoding='utf-8'),indent=1,ensure_ascii=False)
json.dump([{"id":"F001","reply":"fixed","text":"The upright end of wall-1 is gone; it now ends at 845,727. floor-1 runs on over the shelf without a seam, up to the pit's edge, and nothing crosses its start. wall-4 is new and pale (F-03): from 845,727 along the rock by 825,705 to 808,674, then west along the foot of the steep bank to the pit's corner at 763,676. wall-3 is unchanged and keeps its full strength along the shelf, as a pit needs one closed line. The handoff chasm-shelves-left-out now leaves this piece out, and hall-shelf-unreached explains it.","changed":["wall-1","wall-4","floor-1"]}],open('out/replies.json','w',encoding='utf-8'),indent=1)
p='out/report.md'; s=open(p,encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("There were no remarks and no findings.\n","""This run is for a regeneration ticket. Only the north corner of the hall changed; the rest is as the last run left it.

## Remarks and findings
- ticket-2026-12-31 and F001: done. The upright end of wall-1 is taken away. The ice shelf north of the pit is floor now, open to the hall, with a pale line (wall-4) along the rock. The heights bear this out: the ice falls smoothly from about 49 to 46 yalm along the shelf, and rises steeply only north of y 674.
- The line between the shelf and the pit (wall-3) keeps its full strength, as it is part of the pit's one closed outline.
""")
r("- The ice shelves beside the chasm,","- The steep ice beside the chasm, but for the shelf named above,")
r("- Whether people can stand in the north corner of the hall, behind the unseen wall.","- Whether people can stand in the north corner of the hall and on the shelf, behind the unseen wall. By the data they cannot. If they can, wall-4 gets its full strength.\n- The west end of the shelf, from about x 780 to the pit's line at 763 to 768, is a steep flank. It is drawn as floor up to the line, so that no strip is left between them.")
open(p,'w',encoding='utf-8').write(s)
