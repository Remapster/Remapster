import json
h=json.load(open('out/handoff.json'))
h[0]['applies_to']['box']=[1176,796,1320,936]
h+=[{"id":"ways-solid","for":["reviewer"],"text":"The ways past the three exits are marked data-covered=no: the same cave roof lies over the whole map, and the game map draws their walls solid.","applies_to":{"box":[712,856,1364,957]}},
{"id":"door-width","for":["reviewer"],"text":"Both door openings are 8 px between the lines. The game's box for the door is 10 px wide and reaches into the rock; the hole in the rock itself is about 6.5 px.","applies_to":{"box":[856,880,1256,976]}},
{"id":"tone-lowest","for":["reviewer"],"text":"The lowest tone height is set to -52.5, so that the east half, about 17 yalms lower, has one even tone. With the default a tone border ran through the north-east hall."}]
json.dump(h,open('out/handoff.json','w'),indent=1)
