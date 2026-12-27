import json
h=json.load(open('out/handoff.json'))
h=[e for e in h if e['id']!='mud-over-walls']
for e in h:
    if e['id']=='mud-tint':
        e['text']=e['text'].split(' The fill stops short')[0]+" The fill follows the drawn floor of the mud ways up to the inner edge of the bank lines, and leaves the bridges, the ramp and all islets free."
h.append({"id":"mud-over-walls","for":["reviewer"],"text":"For F004: compose paints decorations over the walls, so a fill that reaches the wall line tints the wall green. compose also gives the banks a slight hand-drawn wobble that the fill does not get, so hairlines under about 1 px can stay. I tried the same fill on the other layers: on water the floor hides it, on stairs it lies under the walls and fits exactly. I did not use stairs, as mud is not stairs. The full cure is in compose: paint such a ground fill between floor and walls.","applies_to":{"box":[574,724,1460,1390]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F004","reply":"partly","text":"The three fills are drawn anew from the points of the drawn mud floor, so the wide gaps at the bends and the gaps along the bridges are gone. The edge is not on the wall line but at the inner edge of the wall (1.4 px in): compose paints decorations over the walls, and in a test with the edge on the wall line every bank and bridge line turned half green. Hairlines under about 1 px stay in places, where compose wobbles the bank and not the fill, and in places the fill still touches the wall a little. Removing them needs a change in compose, see the handoff mud-over-walls. The fill also leaves the new ramp and the six new islets free. decor-check lists those six islets: their lines are thinner, so I let the fill go 0.6 px closer there on purpose.","changed":["mud.north-west","mud.east","mud.south"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read().split('\n# Round r1')[0].replace('and leaves out the bridges and the two islets','and leaves out the bridges, the ramp and the islets')
r+='''
# Round r1

- F004, partly: the mud fill is drawn anew from the cartographer's own points. The wide pale gaps are gone. Hairlines under about 1 px remain in places, because compose paints this fill over the walls and wobbles only the walls. The rest is compose's part (handoff `mud-over-walls`).
- The fill leaves the new ramp and the six new islets free.
- Labels, furnace huts and the ways down are unchanged.
'''
open('out/report.md','w').write(r)
