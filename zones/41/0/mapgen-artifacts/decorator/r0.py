import json
p='out/decor.svg'; s=open(p).read()
a='L1132,1376 L1134,1398 L1132,1408 L1140,1408 L1142,1392 L1140,1374 '
assert s.count(a)==1
open(p,'w').write(s.replace(a,'L1132,1376 L1136,1379 L1140,1378 L1140,1374 '))
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='closed-ways-no-decor':
        e['text']="The three closings (roots at the tower gate, rocks in the north-west and south-east caves) get no decor: the game map draws none of them, they are some 5 to 13 px in size, and a wall closes each way. Behind them there were no stairs, exit labels or arrows left to take out."
        e['applies_to']={"box":[458,646,1160,1432]}
    if e['id']=='names-from-original':
        e['text']="The game map of 41/0 prints no place names, only its title. Both labels come from the original 126/0 and are kept, since an event has the names of the place it copies (battlefield page). No file in this sandbox but the inherited labels has the name Sea of Shumeyo, so its spelling is unchecked."
h+=[
{"id":"sea-behind-south-cave","for":["reviewer"],"text":"The cave's end south of the rocks is left out now (E-11), so the sea is closed over it: its cut-out ends at the new wall, y 1379, where it ran to y 1408. The game map still shows that end of the cave; the difference is meant.","applies_to":{"box":[1126,1373,1146,1430]}},
{"id":"tower-keeps-name","for":["reviewer"],"text":"Nobody can enter Delkfutt's Tower here, but N-15 lets landmarks keep their names, and the tower is a landmark of the game map with no rooms on this map or label for one. So its name and leader stay. If the tower counts as a building people enter, the label place.delkfutts-tower has to go; its shape stays either way.","applies_to":{"box":[589,500,776,812]}},
{"id":"sea-name-one-line","for":["reviewer"],"text":"Sea of Shumeyo has the type sea already. It stands on one line, not one word to a line: its note says type, line breaks and place are those of the new 126/0, and this run keeps what the original changed. There is no water-names.json here and the original's labels are not in this sandbox, so I could not check that. If 126/0 has one word to a line, this label should too.","applies_to":{"box":[936,357,1893,415]}}]
json.dump(h,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Decorator, map 41/0, round r0

No feedback and no findings this round. The work was the regeneration ticket.

- **Behind the closings (E-11):** the sea had a cut-out for the end of the south-east cave, which is gone from the floorplan and left a bare patch in the water. The sea now closes round the cave's new end. There were no stairs, exit labels or arrows behind the three closings to take out.
- **Names (N-15):** no name taken out. No room is named on this map. Delkfutt's Tower is a landmark, and landmarks keep their names.
- **Sea of Shumeyo:** it has the type "sea" already. I left it on one line: its note says the line breaks and place are those of the new 126/0.
- Everything else is unchanged.

## Unsure

- Whether Delkfutt's Tower should lose its name. Players enter it from the original but not here; I read it as a landmark.
- Whether Sea of Shumeyo should have one word to a line, as the ticket says. There is no water-names.json here, and I could not see the labels of 126/0 to check the note.
- The leader of Delkfutt's Tower crosses two cave walls, as in the original.
""")
