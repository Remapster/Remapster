import json
json.dump([
{"id":"F009","reply":"fixed","text":"At all four bulges the rim now runs round the foot of the rock, on the points you gave, and the floor behind it is out. I checked each against the heights. At F-10 the way between the rock and the hut stays open; the hut is as it was.","changed":["wall-t004e8.1","wall-t90857.1","wall-t07dd9.1","wall-tfcd61.1","floor-1"]},
{"id":"F010","reply":"fixed","text":"The arch ledge-90 is gone. The hump has a closed natural outline round its foot, wall-20, and the floor has a hole there. The two smaller humps at (908,1275) and (1267,1211), about 14 px wide and also steep, have no outline: they are left to the decorator as rocks.","changed":["ledge-90","wall-20","floor-1"]},
{"id":"F012","reply":"fixed","text":"Both ledges are drawn. The upper one, ledge-92, runs from an open end at (853,965) to the corner of ledge-tfa91e.1 at (883,970). The lower one, ledge-93, runs from ledge-13 to an open end at (873,975). It starts at ledge-13's own point (841,977), 3 px below the spot you named, so that the lines share a point. The shelf is open in the west and the turn in the east.","changed":["ledge-92","ledge-93"]},
{"id":"F013","reply":"fixed","text":"ledge-t4f154.2 is taken out. The ledge now ends under the bridge on its south-east edge, at (1147,853), and that edge runs on to the plateau alone.","changed":["ledge-t4f154.2"]}
],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='rocks':
        e['text']="The hump at (851,1206) is steep all round and nobody climbs it: a closed outline (wall-20) with bare paper inside, no arch. The game map also draws rings at (908,1275) and (1267,1211): humps 3 to 4 yalms high, about 14 px wide, on plain floor here. Rocks for these two are the decorator's."
h.append({"id":"bridge-way-down","for":["decorator","reviewer"],"text":"The way from the camp valley to the west plank bridge zigzags: in at the west end by (846,968), down the shelf to the east, round the open end of the lower ledge at (878,975), and back west to the bridge. ledge-92 and ledge-93 are its two edges; their free ends are meant. People walk it both ways, so it needs no red arrow.","applies_to":{"box":[838,960,888,990]}})
h.append({"id":"south-rope-bridge-ledge","for":["decorator","reviewer"],"text":"The ledge west of the rock pillar runs on for about 20 px beside the south rope bridge, down to (1130,874). It is left out there on purpose (F013): the bridge's edge stands for both.","applies_to":{"box":[1126,848,1152,880]}})
json.dump(h,open('out/handoff.json','w'),indent=1,ensure_ascii=False)
p='out/report.md'; r=open(p).read()
r=r.replace("round r0 of the regeneration run","rounds r0 and r1 of the regeneration run").replace("There were two remarks and no findings. Everything else in the drawing is as the last run left it.","There were two remarks, done in r0, and four findings, all fixed in r1. Everything else in the drawing is as the last run left it.")
r=r.replace("**Left out on purpose**","""**Changed in r1**
- F009: at four rock bulges (F-7, F-10, G-10, I-10) the rim runs round the foot of the rock, and the floor behind it is out.
- F010: the hump at (851,1206) is a closed outline with bare paper inside; its arch is gone.
- F012: the way down to the west plank bridge has its two ledges, so that its zigzag shows.
- F013: the ledge along the south rope bridge ends on the bridge's edge.

**Left out on purpose**""").replace("**Unsure**\n","**Unsure**\n- Whether the two smaller humps at (908,1275) and (1267,1211) should have an outline too. They are as steep, but only about 14 px wide, and are left to the decorator as rocks.\n")
open(p,'w').write(r)
