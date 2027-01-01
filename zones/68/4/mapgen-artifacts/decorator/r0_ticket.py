import json
p='out/handoff.json'; d=json.load(open(p))
for e in d:
    if e['id']=='north-way-tone-edge':
        e['for']=['reviewer']
        e['text']="The faint edge in the floor tone across the north way at about y 973 is the step of height tone that F004 asked for, made by compose as the way goes down to 68/5. It is no mistake and not from the decor. My last run had listed it as of unknown cause."
json.dump(d,open(p,'w'),indent=2)
open('out/report.md','w').write('''# Decorator, map 68/4 (Aydeewa Subterrane), r0

Run for a regeneration ticket about ledge-2, which is the cartographer's. No findings for the decorator. `decor.svg` and `labels.json` are unchanged.

- **Ticket**: the new floorplan has ledge-1 only. Nothing of the decor or the labels lay on or near ledge-2, so nothing had to follow.
- **way-down-arrow**: was done in the last run and still holds. The red one-way arrow (`rm-one-way`, K 0.3) stands at (1056, 942) and points north, its tail at about y 947 and its tip at about y 932. In the new preview the red touches no wall. No ledge is drawn for it.
- **Water, landmarks, other decorations, stairs**: none, as the game map draws none.
- **Labels**: the two Wajaom Woodlands exits pass the label check. The passage to 68/5 has no name or brown arrow (E-04).
- **Handoff**: `north-way-tone-edge` is corrected. The faint edge at about y 973 is the height tone of F004, no mistake.

## Unsure

- The red arrow is very small when the whole map is seen at once. The remark gives its size, and the way is too narrow for a much larger one.
- The west label stands about 40 px lower than on the game map, to keep its two lines between two grid lines (N-05).
''')
