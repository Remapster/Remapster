import json
h=[e for e in json.load(open('out/handoff.json')) if e['id'] not in('tower-stairs-covered','tower-ways-no-context')]
box={'box':[730,880,1255,1330]}
h.insert(0,{"id":"tower-rings-gone","for":["decorator","reviewer"],"applies_to":box,"text":"As the remark tower-rings-out asks, nothing of the six towers' plan is drawn any more: no ring, no laid floor, no covered way. The natural ground runs on under each, with no hole and no line. Each needs its tower stencil to make sense (L-01). Middles of the towers: (752,912), (1104,912), (1008,1072), (880,1200), (1232,1040), (1072,1296). Zone lines to Pso'Xja: (752,895), (1104,895), (1008,1055), (863,1200), (1215,1040), (1072,1313), in the same order."})
h.insert(1,{"id":"tower-stairwell-drops","for":["reviewer"],"applies_to":box,"text":"The check for drops names drops of 8 to 13 yalms beside the six towers, for instance at (1010,1041) and (1201,1043). They are the stairwells to Pso'Xja, which lie under the ground round the towers. They have no line on purpose, by the remark tower-rings-out. No way past these six exits is drawn either: the tower stands for the door."})
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
r=open('out/report.md').read()
a=r.index('## This round'); b=r.index('The rest of this report')
r=r[:a]+"""## This round

- tower-rings-out, done: the plan of all six towers is out, with its rooms, light floor, dashed stairs and paper-coloured strips (floor-10 to floor-27, wall-8 to wall-19, and their six groups). The ground under them had no hole, so it runs on. No line lies within 23 px of a tower's middle. No cliff, ledge or ramp was changed, and all six exits to Pso'Xja are still reached.
- dry-hollows-pits, still holds: the three pits are marked, brown in the preview, and unchanged.
- Entrance signs (#910): nothing in the drawing needed a change for them. The style guide pages I have say nothing about signs, so I leave them to the decorator.
- The check for drops now names 145 places, against 98 in the last run. The tallest are the stairwells of the towers, which have no line now on purpose. I did not go through the whole list one by one.
- Unseen walls and drops: measured again without the tower rooms. The same kind of result as before: four unseen walls under 3 yalms long lie more than 5 px from a drawn line, too small to draw.

"""+r[b:]
old=[l for l in r.splitlines(True) if l.startswith('- Six towers, each a round room')]
assert len(old)==1
r=r.replace(old[0],"- The six towers are not in the drawing: the decorator's tower stencils stand for them.\n")
o="The stairway under the ground made them."; assert o in r
open('out/report.md','w').write(r)
