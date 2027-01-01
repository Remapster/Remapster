import json
h=json.load(open('out/handoff.json')); out=[]; seen=set()
for e in h:
    if e['id'] in seen: continue
    seen.add(e['id'])
    if e['id']=='footbridges':
        e['text']="26 wooden footbridges, 13 by 5 px, are small built floors on floor-L1 over the gullies between the corner terraces and the side terraces. Each has one solid line, along its long side towards the hall, which joins the terrace edge on both sides. The side towards the cliff has none, as two lines would close up at this width. The short ends are open: people step on and off there. The short faint lines are the gully's two sides under each bridge. Draw no planks or stairs over them."
    if e['id']=='corner-shelves':
        e['text']="The 13 corner shelves lie about 4 yalm over the hall floor and 4 yalm under the terraces. Each is closed in by lines on the map: the gully under the bridges is the shelf running on to the cliff, below the bridges' solid edge. That is right."
    out.append(e)
json.dump(out,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F003","reply":"fixed","text":"All 26 bridges have one solid rm-s-wall line on walls along the long side towards the hall. Each joins the two ledge ends you list and shares their end points. The short ends, the side towards the cliff, the light floors and the faint lines on walls-hidden are unchanged. The height map shows the bridges of the north hall about 4 yalm over the shelf, as you say. lint now names only the free ends at the ramps, at ledge-20 and in the tunnel chambers. I have only 66/6 in my folder and could not lay it beside 66/4.","changed":[f"ledge-{i}" for i in range(105,131)]}],open('out/replies.json','w'),indent=2)
r=open('out/report.md').read()
def sub(a,b):
    global r
    assert r.count(a)==1,a
    r=r.replace(a,b)
sub("round r1\n","regeneration run, round r0\n")
i=r.index("- F001, fixed"); j=r.index("## Drawn")
r=r[:i]+"- F003, fixed: each of the 26 footbridges has a solid line along its long side towards the hall (ledge-105 to ledge-130). It joins the two ends of the terrace edge. The faint lines under the bridges and the light floors stay as they were. This is also what the regeneration ticket asks for.\n\nNothing else in the drawing changed. In the handoff, the notes on the footbridges and corner shelves are up to date, and one that stood there twice is there once.\n\n"+r[j:]
sub("- Edge lines along the footbridges: at 5 px width they would close up.","- A line along the footbridges' side towards the cliff: at 5 px width two lines would close up.")
sub("- Whether the footbridges look the same as on 66/4, 66/7 and 66/9.","- Whether the footbridges look the same as on 66/4, 66/7 and 66/9. I have only this map in my folder.")
sub("the ramps and slopes, and ledges that end at a footbridge. They are right.","the three ramps, the low step in the east hall and the ledges in the tunnel chambers. They are right.")
open('out/report.md','w').write(r)
