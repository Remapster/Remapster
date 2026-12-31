import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='islet-apart':
        e['text']="Islet and mainland are not joined on this map. Two ledges part the islet: ledge-t1ce37 and ledge-38 (remark drop-f6). On both, people only get down from east to west, so svgq reach names exits z1ga, z1ge and z1gi and the ground between the ledges; that is no mistake."
    if e['id']=='islet-ledge':
        e['text']="ledge-t1ce37 is a drop of about 2 yalms, the east side higher; the game map does not draw it. stops.geojson has it as a drop down to the west with no way back up. That comes from the simulated walker, not from a try in the game."
h.append({"id":"islet-ledge-west","for":["decorator","reviewer"],"text":"New: ledge-38, drawn for remark drop-f6, from wall-7 to wall-10 with no gap. The ground falls by 2 to 3.5 yalms from east to west; tried in the game: people drop down and never get back up. The game map does not draw it. It needs a red one-way arrow (E-09), tail on the east side, head on the west side.","applies_to":{"box":[708,710,738,762]}})
h.append({"id":"bare-islets-pale","for":["decorator","reviewer"],"text":"wall-1 and wall-3, the coasts of the two bare islets, are paler on purpose (data-unreached, remark bare-islets-paler, S-02). All other coast stays at full strength.","applies_to":{"box":[168,477,1382,743]}})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F001","reply":"fixed","text":"wall-1 and wall-3 have data-unreached=\"1\" and show paler in the preview. Their shapes are the same; wall-2, wall-4 and wall-5 are as they were.","changed":["wall-1","wall-3"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write('''# Bhaflau Thickets, map 52/2, round r0 (regeneration ticket)

## Remarks and findings
- **bare-islets-paler**, and finding F001: done. The coasts of the two bare islets (wall-1, wall-3) are marked as a part nobody can reach and show paler. Their shapes are the same, and all other coast keeps its full strength.
- **drop-f6**: done. The new ledge, ledge-38, runs along the points of the remark from wall-7 to wall-10, with no gap. Both walls and the floor got a point where it meets them; their shapes are the same to within half a px.
- The ticket's reason (scrub as bush, the signal tower) concerns the decorator's files. Nothing in the drawing changed for it.

Everything else is as in the last run.

## Moved or left out on purpose, from the last run
- The wooded high ground is left out, though the data counts it as floor.
- The islet's east coast is moved out by up to about 60 px, so that land lies over two tunnels.
- The islet has a second ledge at x 792 that the game map does not draw (a drop of about 2 yalms).
- The two tents in the south hollow are plain floor.

## Unsure
- The ledge at x 792: the simulated walker finds it one-way, down to the west. I know of no try in the game.
- The valley's south-east edge, from (1064, 1212) to (1114, 1230): only the game map shows it.
- The islet's south-west edge: the ground goes on flat there.
- Whether the hollow on the islet holds water.
- Where the south tunnel leads.

## Checks
- I looked at the preview of the whole map, and closely at Tandjana Islet beside the game map.
- `svgq.py lint` names five open ends: four of the coast, one at the pool.
- `svgq.py reach` names nothing but what the handoff says is meant.
- `svgq.py doors` names all three doors; see the handoff.
- `measure.py drops` lists 131 drops beside walked floor with no line. The tallest are at the tunnels and the high ground. I did not go through them again this round.
''')
