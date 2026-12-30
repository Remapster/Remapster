import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id']!='pits-as-ponds']
def put(id,box,text): h.append({"id":id,"for":["reviewer"],"text":text,"applies_to":{"box":box}})
put("hollows-dry",[930,832,1246,1342],"Remark dry-hollows-no-water: the three ponds are taken out and nothing stands in their place. compose fills the hollows brown from the cartographer's pit marks. The game map tints them grey-green; that difference is meant.")
put("ledge-drops-no-arrow",[840,700,1280,1250],"No red one-way arrow is drawn. stops.geojson has drops of up to 15.6 yalms at ten places on the ledges, near (1207,849), (848,1111), (1046,1169), (978,1238), (1105,1110), (1143,1072), (1143,1037), (1265,713), (945,969) and (1014,974). At each, an unseen wall that stops people both ways stands at the top within about 6 px, and the pattern repeats, so I take them for a repeated ledge piece and no way down. This is a judgement from the data and not tried in the game. The shorter drops of 1.7 to 2 yalms, marked as having no way back, are left without an arrow too; I did not look into those one by one.")
put("psoxja-label-grid-lines",[1050,685,1380,1380],"Two Pso'Xja labels fail the grid line check. North tower (z33c): the line at y 704 runs through the top of the name; its place was changed on master and the message says to keep it. East tower (z338): the line at y 1344 runs between the name and its map number, through no word. 30 px higher the label would fit between the lines, but the arrow's head would then come onto the edge of the ground.")
put("psoxja-map-numbers",[520,685,1380,1470],"compose writes a map number under each Pso'Xja name, as E-04 now says. The remark psoxja-one-arrow of 2026-12-25 says the names stay without one. The numbers do not come from labels.json.")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Report, decorator, 111/0, r0

Changed in this run
- Feedback dry-hollows-no-water: pond.north, pond.middle and pond.south are out of decor.svg, with nothing in their place. They had no edge of their own. In the preview all three hollows are brown.

Unchanged
- labels.json, with the places of z33a and z33c as changed on master.
- Feedback psoxja-one-arrow: each of the six exits still has one arrow and no leader.
- F001, F002, F003: nothing they concern was touched. As before, F001 holds only in part: the middle tower's arrow is long and crosses terraces, as the feedback asks.
- The sea, the towers with their stairs, and the four other exits.
- The ticket's reason (#282) concerns compose and the drawing; nothing in the decor needed a change for it.

Checks
- Leaders and decor-check: OK.
- Labels: 3 of 11 do not pass, all left as they are.
  - North tower's Pso'Xja (z33c): the grid line at y 704 runs through the top of the name. Its place comes from master.
  - East tower's Pso'Xja (z338): the grid line at y 1344 runs between the name and its map number. Higher up, the arrow's head would touch the edge of the ground.
  - Sea of Shu'Meyo: its box is 0.3 px from the coast line; in the preview the letters stand clear. Its place comes from the earlier regeneration ticket.

Unsure
- One-way drops: the data shows drops of about 15 yalms at ten places on the ledges, each with an unseen wall at its top. I drew no red arrows. Somebody who can try it in the game should confirm; the places are in handoff.json. I did not look one by one at the shorter drops of 1.7 to 2 yalms.
- compose writes a map number under each Pso'Xja name (E-04), while psoxja-one-arrow says the names have none.
- Where the sea ends in the north and south is still my choice: no source shows a shore there.
""")
