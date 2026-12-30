import json
banks=['ledge-%d'%i for i in range(302,323)]
json.dump([
{"id":"F006","reply":"fixed","text":"You are right: hill and rock are one barrier. The hill's outline now runs on round the rock by your points, with no floor inside. The rock's own outline, wall-tfe06f, is part of wall-301 now. The way round the east end is open.","changed":["wall-301","wall-tfe06f","floor-1"]},
{"id":"F007","reply":"fixed","text":"One ledge along each bank, at the seam in the height map: ledge-302 to ledge-321 at all the places you list, and ledge-322 for the bank at F-7. At the bends the seam splits in two round a small shelf. I tested each of these for a way up: the best one is still about 62 degrees, so each bank is one line there with no gap. No line crosses the trail. The lines end where the step between neighbouring heights falls to about 1 yalm, not half a yalm, as the slope itself hides smaller ones. The game map draws none of these banks; a handoff tells the editor.","changed":banks},
{"id":"F008","reply":"fixed","text":"ledge-323 runs from wall-tb1474 along the seam to 1010,1485. A search of barriers.geojson found two more steps of the same shape, so they have a ledge too: ledge-324 at G-11 (940,1385 to 912,1389) and ledge-325 at K-11 (1420,1321 to 1391,1325).","changed":["ledge-323","ledge-324","ledge-325"]}
],open('out/replies.json','w'),indent=1)
p='out/handoff.json';h=json.load(open(p))
h=[e for e in h if e['id'] not in('trail-banks','rock-steps')]
h.append({"applies_to":{"box":[740,605,1410,1340]},"for":["decorator","reviewer","editor"],"id":"trail-banks","text":"In ten stretches the trail lies in a cut with rock banks of 3 to 4 yalms, which nobody walks up (F007). Each bank has a ledge, ledge-302 to ledge-321, and ledge-322 is a bank at F-7. The game map draws none of them. The road runs between the two lines and must stay clear of them. The ends are open on purpose: there the bank runs out."})
h.append({"applies_to":{"box":[905,1315,1425,1490]},"for":["decorator","reviewer"],"id":"rock-steps","text":"Three rock steps of about 2 yalms run from a wall into the floor and end open, as people walk round them: ledge-323 at (995,1486), ledge-324 at (926,1390) and ledge-325 at (1405,1326). tree-41 stands on ledge-323 and may have to move a little."})
json.dump(h,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
a=r.index('- The banks of the sunken trails'); b=r.index('\n',a)
r=r[:a]+'- The wooden posts before Davoi and small round things in Spore Hollow have no lines.'+r[b:]
a=r.index('- The north bank of the sunken trail'); b=r.index('\n',a)+1
r=r[:a]+r[b:]
r+='''
# Round r1

- F006, fixed: the hill south of Spore Hollow and the rock at its tip are one outline now, wall-301. wall-tfe06f is part of it.
- F007, fixed: the banks of the sunken trail have ledges, ledge-302 to ledge-322, measured from the height map. The bends have no gap, as the best way up there is about 62 degrees.
- F008, fixed: ledge-323. Two more steps of the same shape, at G-11 and K-11, got ledge-324 and ledge-325.

Unsure:
- The game map draws none of the trail's banks. They follow W-05; an editor may find them too much.
- Short rock steps of about 10 yalms long and 1.6 yalms high, beside the trail and in the open ground, have no line. The one at the foot of the west slope, about (690,1128) to (688,1164), has none either: it is broken and low.
'''
open('out/report.md','w').write(r)
