import json
p='out/handoff.json'; h=json.load(open(p))
for x in h:
    if x['id']=='blacksmiths-leader': x['text']="The leader of Blacksmiths' Guild Salesroom crosses the dashed outline of room 489 and one street wall. The room lies under the upper terrace, so the leader has to cross the terrace's edge as well; the game map's leader takes the same way."
h.append({"id":"warehouse-leader","for":["reviewer"],"text":"svgq leaders says the leader of Warehouse ends off room 489. The Warehouse has no room number, so it is measured against its neighbour; the leader ends on the Warehouse's own floor.","applies_to":{"box":[857,1160,886,1205]}})
json.dump(h,open(p,'w'),indent=1)
p='out/report.md'; t=open(p).read()
t=t.replace("round r0\n","round r1\n",1).replace("## Drawn","""## Changed in r1
- The floorplan now dashes the rooms under the terraces. I took out the inn's counter: it lies under the terrace, and its solid lines read as a thing standing on top.
- Everything else still fits the new floorplan and is unchanged.

## Drawn""",1).replace(" nobody walks, and the inn's counter."," nobody walks.")
t=t.rstrip()+"\n- The leader check measures the Warehouse against room 489, as the Warehouse has no room number; the leader ends on the Warehouse's floor.\n"
open(p,'w').write(t)
