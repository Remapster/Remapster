import json
h=json.load(open('out/handoff.json')); by={e['id']:e for e in h}
r=by['ravine']; r.pop('meant',None)
r['text']=("The ravine is a pit now (ravine-as-pit, F007): wall-61 is one closed line round it, along the valley's edge too, with data-pit, and compose fills it brown. floor-19 and wall-20 are gone. Decorator: take out the hand-made fill ravine-ground, since it would hide the brown. The broken rope bridge, from about (1225,1095) to (1270,1118), stays on top as it is. The line has its full strength, as the pit borders walked floor.")
h.append({"id":"coast-headland-e11","for":["decorator","reviewer"],"applies_to":{"box":[676,1340,744,1396]},
"text":"The jog in wall-62 is gone (coast-hook-e11, F008). The coast now runs (737,1356), (720,1356), (704,1355), (690,1356), (684,1362), (684,1371), (688,1380). Decorator: the edge of water.sea takes these points in place of (707,1359), (700,1358), (700,1352), (686,1362). The thin rock spur up to (673,1345) is left out on purpose."})
h.append({"id":"river-crossings","for":["decorator","reviewer"],"applies_to":{"box":[845,576,1148,822]},
"text":"People walk through the river here (river-crossing-shores). wall-65 on the north bank, (850,583) to (885,590), and wall-67 on the south bank, (1129,816) to (1146,817), are much lighter shore lines on purpose, not faded or missing wall. Their course is the old one, so the water keeps its edge. Keep both stretches clear of stencils and labels."})
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
json.dump([
{"id":"F007","reply":"fixed","text":"wall-61 is one closed line round the ravine, along the valley's edge too, with data-pit=\"1\"; floor-19 and wall-20 are gone, and the preview fills it brown. The line now has its full strength, as it borders walked floor. A 2 px notch at (1205,1102) went too. ravine-ground is the decorator's to take out; the handoff ravine says so.","changed":["wall-61","wall-20","floor-19"]},
{"id":"F008","reply":"fixed","text":"The jog is gone. wall-62 runs on evenly from (737,1356) at y 1355 to 1356 and round the tip, which lies 2 px farther west, nearer the rock in the texture. The thin spur to (673,1345) is left out. The handoff coast-headland-e11 gives the decorator the new points for water.sea.","changed":["wall-62"]}],
open('out/replies.json','w'),indent=2)
p='out/report.md'; s=open(p).read(); t='# Misareaux Coast, map 25/0\n'; assert s.startswith(t)
new='''
## This run, round r0 (regeneration ticket, 2026-12-31)
- ravine-as-pit, F007: the ravine at J-9 is one closed wall line (wall-61) marked as a pit; its floor and wall-20 are gone. Its line is no longer at half opacity, because it borders walked floor. A 2 px notch in it is left out.
- coast-hook-e11, F008: the jog in the coast (wall-62) is gone. The line runs on evenly and round the tip, which moved 2 px west. The thin rock spur there is left out.
- river-crossing-shores: the two stretches of shore are pieces of their own, wall-65 (north) and wall-67 (south), and much lighter. Course and place are unchanged; the shore beside them keeps its full line (wall-5, wall-66, wall-9, wall-68).
- The ticket's hills and the nation's banner are the decorator's. Nothing in the drawing changed for them.
- Still to do by the decorator: take out ravine-ground, and give water.sea the new edge at E-11.
- `svgq.py finish`: all four exits are reachable. It lists 32 loose ends and four doors with no line, at the ramps, tunnels, river and coast ends the handoffs describe. It also lists 26 drops with no line beside walked floor; I read the list but did not check each place in the pictures.

Unsure:
- Whether the editors want the far side of the pit paler. One closed line can have only one strength.
- The south crossing is short, 17 px, and its light line is hard to see at full map size.

'''
s=t+new+s[len(t):].lstrip('\n').replace('## This run, round r0 (regeneration ticket, 2026-12-27)','# The run of 2026-12-27',1)
open(p,'w').write(s)
