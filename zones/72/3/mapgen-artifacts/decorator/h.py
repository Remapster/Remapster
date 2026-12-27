import json
h=[e for e in json.load(open('out/handoff.json')) if e['id']!='north-flight-width']
h[1]['text']="The three platforms (ids basin.*) and the four low three-cornered column bases in the hall are not on the game map. They are in the texture and the height map, and are drawn because they help people find their way in the bare hall. People can step on the platforms (0.5 to 1 yalm high); the paper colour in them does not mean closed floor."
h.append({"id":"arrow-slanted","for":["reviewer"],"text":"The one-way arrow into the low court is slanted, and its anchor lies about 11 px before the ledge. Straight down with the anchor on the edge, its head would run into the outer wall.","applies_to":{"box":[980,1070,1026,1164]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
