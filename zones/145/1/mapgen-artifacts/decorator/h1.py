import json
h={e['id']:e for e in json.load(open('out/handoff.json'))}
del h['waded-channels-plain']
h['channels-pond']={"id":"channels-pond","for":["reviewer"],"text":"The four sunken channels, three in the north camps and the one under the stone bridge at (849,1280), are filled with the pond colour, rm-f-pond, up to the floorplan's shores and the cave walls (F006, W-12). They have no edge of their own from me: the shores are the floorplan's, light on purpose. The game map shows plain ground there. The small puddles stay plain floor. This takes back waded-channels-plain, my older note. For the editor: whether people can wade through is not proved.","applies_to":{"box":[796,538,1020,868]}}
json.dump(list(h.values()),open('out/handoff.json','w'),indent=2)
