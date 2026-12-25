import json
p='out/labels.json'; d=json.load(open(p))
n={"place.delkfutts-tower":"brief: the tower is named there; the label is the original's (126/0), kept as it was. The game map of this event draws the tower but prints no name. It stands north of the cave with a leader to the tower",
"water.sea-of-shumeyo":"brief: this map is an alternate of 126/0 and keeps what is finished there; the label is the original's, kept as it was. The game map of this event prints no name on the sea, and no other file here has it"}
for l in d['labels']: l['note']=n[l['id']]
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
h=[
{"id":"names-from-original","for":["reviewer"],"text":"The game map of 41/0 prints no place names, only its title. Both labels come from the original 126/0 and are kept, since an event has the names of the place it copies (battlefield page). The old notes said 'gamemap: printed at'; that is not so here, and I corrected them. No file in this sandbox but the inherited labels has the name Sea of Shumeyo, so I could not check it.","applies_to":{"box":[589,357,1462,573]}},
{"id":"closed-ways-no-decor","for":["reviewer"],"text":"The three blocks of the table (roots at the tower gate, rocks in the south-east cave, and the rocks in the north-west cave the table lacks) get no decor. The game map draws none of them, they are some 5 to 13 px in size, and the floorplan already closes each way with a wall line. Their three exits are gone, so there are no exit labels or arrows.","applies_to":{"box":[458,646,816,781]}},
{"id":"tower-leader","for":["reviewer"],"text":"svgq leaders reports the leader of Delkfutt's Tower: it crosses both walls of the north-west cave and ends on the tower, not on floor. It is unchanged from the finished original: the cave lies between label and tower.","applies_to":{"box":[690,575,710,750]}},
{"id":"conduits-over-walls","for":["reviewer"],"text":"svgq decor-check reports the conduits, the great wall and the tower on walls. They are unchanged from the original and lie there in the texture maps too.","applies_to":{"box":[577,688,1248,1358]}}]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Decorator, map 41/0, round r0

No feedback and no findings this round.

- `decor.svg` is unchanged from the original 126/0. I compared the coast, islets, pit, conduits, great wall and tower with the game map and the texture maps.
- The three closed ways get no decor, exit label or arrow: the wall lines of the floorplan show that they are closed, and the game map draws no roots or rocks.
- Both labels keep their text and position. I corrected only their notes: this game map prints no place names.

## Unsure

- Whether the editors want the two names of the original here, since the event's game map does not print them. I could not check "Sea of Shumeyo" against any other file.
- Whether the roots at the tower gate should show. They are the only visible reason why the gate is closed.
- The leader of Delkfutt's Tower crosses two cave walls, as in the original.
""")
