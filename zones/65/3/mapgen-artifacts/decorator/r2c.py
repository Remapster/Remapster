import json
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id'] not in('streams-need-floor-cut','closed-houses')]
h+=[{"id":"closed-houses","for":["reviewer","cartographer"],"meant":True,"text":"The four stilt houses, which nobody enters, are drawn as on 65/1, after F008: round side into the hill, shallow front to the court. They cover the bulge of the court wall, and the court wall reaches each of them on both sides. decor-check reports their fill on those walls: that is meant.","applies_to":{"box":[877,893,1174,1156]}},
{"id":"house-fronts-doubled","for":["cartographer"],"text":"Each house now draws its own front, so the short front walls wall-36, wall-37, wall-53 and wall-54 lie about 1 px beside it and make the front look thicker than the rest. They can go, if nothing else needs them.","applies_to":{"box":[883,910,1165,1138]}}]
json.dump(h,open(p,'w'),indent=1)
json.dump([
{"id":"F006","reply":"fixed","text":"Both streams show on the preview, with the water class and a thin edge, and run under the walkways. They now follow the outlines the cartographer cut out of floor-1, so no paper shows at the banks.","changed":["water.stream-west","water.stream-east"]},
{"id":"F008","reply":"fixed","text":"All four are turned: the round side into the hill, the shallow front to the court. house-north has your path, the others are the same shape turned to their side. The ring is rm-s-decoration, radius 6, at (896,905) and the matching points. The court wall reaches every house. The cartographer's short front walls lie about 1 px beside the new fronts and thicken them; I told the cartographer (house-fronts-doubled).","changed":["house-north","house-south","house-west","house-east","house-dome-north","house-dome-south","house-dome-west","house-dome-east"]}
],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write('''# Mamook, map 65/3, round r2

There is no feedback. Two findings, answered in replies.json.

- F006, fixed: both streams show, along the cartographer's cut in the floor, and run under the walkways.
- F008, fixed: the four stilt houses stand with the round side in the hill and a shallow front to the court, with a paler ring.

## Unsure
- The fronts of the houses look a little thick, as the cartographer's short walls lie beside them (see the handoff).
- In 3D the stream beds look like mud, and the game map shows no water. They are drawn to match 65/1.
- The stream closes off the south-west ground of the west court on the map. People can probably cross the bed, but nobody tried it in the game.
- The one-way arrow is still too large for its place (F001), and the drop is not tried in the game.
''')
