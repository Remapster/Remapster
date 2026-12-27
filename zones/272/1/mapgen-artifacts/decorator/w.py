import json
json.dump([
{"id":"exit-names-foret","for":["reviewer"],"meant":True,"applies_to":{"box":[1484,700,1920,1170]},"text":"The game map prints Foret de Hennetiel once, between its two exits at K-6 and K-9. They are about 470 px apart, more than the 160 px of E-05 for a shared name, so each exit has its own."},
{"id":"exit-cirdas","for":["reviewer"],"meant":True,"applies_to":{"box":[1432,440,1880,520]},"text":"The game map draws the way to Cirdas Caverns but prints no name or arrow there. The name is from exits.json. The arrow points east, where the drawn way ends, not north as the zone line does."},
{"id":"fall-no-arrow","for":["reviewer"],"applies_to":{"box":[966,1160,1046,1216]},"text":"The stream falls some 20 yalms over the ledge at H-9 into the lower pool. The data does not say whether people can jump down here, so there is no red one-way arrow (E-09). If they can, it needs one. The waterfall stencil is left out: it is 40 px high, the pool below only about 26, so it would lie on the floor south of it, and the game map draws none."},
{"id":"basin-colour","for":["reviewer"],"meant":True,"applies_to":{"box":[803,1494,863,1596]},"text":"The basin at G-12 has the river colour, the other pools and the stream the greener pond colour: the game map draws the basin blue-grey and all the others green. The brief's table calls the basin plain ground, but the game map shows it as water."}
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Dho Gates, map 272/1, round r0

No remarks and no findings were open.

## Done

- **Water**: eight areas, each filled up to its walls and shore line. The pools, the spring with its stream and the pool under the fall are green as on the game map; the basin at G-12 is blue-grey.
- **Exit labels**: all four, each arrow starting where its drawn way ends. Foret de Hennetiel stands at both its exits. Marjami Ravine stands nearer to its arrow than on the game map.
- **Left out**: the game map shows no landmarks, trees or other names, and I saw no stairs in the texture, so there are none here. The boulders in the mouth of the spring are left out too, as on the game map.

## Unsure

- Whether people can jump down the fall at H-9. If so, the ledge needs a red one-way arrow.
- The arrow to Cirdas Caverns points east, along the end of the drawn way. The zone line itself faces north.
- Foret de Hennetiel is printed once on the game map, for both exits; here it stands twice.
""")
