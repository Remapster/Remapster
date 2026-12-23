import json
p='out/handoff.json';h=json.load(open(p))
for e in h:
    if e['id']=='drop-hole-mark':
        e['text']="The red arrow at the hole in the south-east room marks a one-way drop. The game's map does not draw the hole; it is in the 3D model and the marker drop_l stands on it."
        e['applies_to']={'box':[1050,1176,1080,1192]}
    if e['id']=='no-water-or-landmarks':
        e['text']="The game's map shows no water, no landmark symbols and no room names here, so none are drawn; the label Lift is the one addition. The open drops and their far walls are already in the floorplan."
h.append({"id":"lift-label","for":["reviewer"],"text":"The label Lift is not on the game's map. It is there because the shaft is now drawn open, without floor, and would not explain itself. The word comes from the brief (lift @093).","applies_to":{"box":[967,967,1081,1081]}})
json.dump(h,open(p,'w'),indent=1)
open('out/notes.md','a').write("""
# Round 3

- F004: the drop hole now has a red arrow that points into the hole, instead of the square and the triangle.
- The lift shaft is now drawn open, so it has the label Lift, as the cartographer's lift-circle entry in the brief suggests. This replaces what round 1 says about the lift having no label.
- Unsure of: how the arrow compares with those on 9/5, 9/12 and 9/14, which are not in this folder; and the word Lift, which the game's map does not print.
""")
