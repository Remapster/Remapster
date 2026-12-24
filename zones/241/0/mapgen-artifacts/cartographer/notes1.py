import json
H=json.load(open('out/handoff.json'))
for x in H:
    if x['id']=='canal': x['text']="The canal by the fountain is cut out of the floor in three pieces, with walls along its sides, dashed under the two small bridges. The water goes in the holes. The sides end on the fountain's outer ring, measured as a circle round (973,1357) with radius 38; there is no line along the ring, so the fountain has to be drawn that large for them to meet it. A fourth piece, a sliver at the south wall near y 1430, is left out: the game map shows no water there."
H+=[{"id":"covered-ways","for":["surveyor","decorator","reviewer"],"text":"The ways under the two earth arches, near (1072,1444) and (884,1648), are covered ways: paper colour, dashed sides, open mouths. The game map covers both, so the surveyor's earth-arches, which says it draws them open, does not hold. The trim that opens the way below is still right for measuring.","applies_to":{"box":[858,1418,1104,1674]}},
{"id":"exit-ways","for":["decorator","reviewer"],"text":"The way to Port Windurst ends at x 610, y 1457 to 1479, going west. The way to East Sarutabaruta bends to the north-east and ends between (1508,1250) and (1524,1266). The arrows start past these ends.","applies_to":{"box":[600,1240,1536,1486]}}]
json.dump(H,open('out/handoff.json','w'),indent=1)
json.dump([
{"id":"F018","reply":"fixed","text":"Both ways are covered ways now: paper floor between the mouths, dashed sides along the measured edges in place of the solid walls, no line across the mouths. The mouths sit where the game map has them, on the nearest points of the measured edges.","changed":["floor-1","floor-8","floor-9","wall-t2c2cb","wall-te340c","wall-t23286","wall-t41c7b","wall-t6f8fb","wall-t49952","wall-t72384","wall-tb9a0b","wall-t555a4","wall-tec67b","wall-tf60e3"]},
{"id":"F016","reply":"fixed","text":"The way east of Leviathan's Gate runs level to the bend and on to the north-east, ending between (1508,1250) and (1524,1266). The way to Port Windurst ends at x 610. The arrows are the decorator's; the new ends are in the handoff.","changed":["floor-7","floor-6"]},
{"id":"F017","reply":"fixed","text":"The canal's long sides end on the fountain's outer ring as measured in the texture, a circle round (973,1357) with radius 38, and no line runs along it. The preview has no fountain, so I could not see them meet the drawn one.","changed":["wall-t87934","wall-tce552","floor-1"]}],open('out/replies.json','w'),indent=1)
s=open('out/report.md').read()
s=s.replace('- Lines on the hilltops, and the tops of the two earth arches: the ways below are open.','- Lines on the hilltops, and the tops of the two earth arches: the ways below are covered ways since round r1.')
s+='''
## Round r1
- F018: the ways under the two earth arches are covered ways, with paper floor and dashed sides. In r0 I followed the surveyor's note; the game map does cover them.
- F016: the way to East Sarutabaruta follows its bend to the north-east; the way to Port Windurst ends at x 610.
- F017: the canal's sides end on the fountain's outer ring, with no line along it. The ring is measured from the texture; the drawn fountain has to match it.
- Nothing else in the drawing changed. Walls that were split got the id of the traced line they run along.
'''
open('out/report.md','w').write(s)
