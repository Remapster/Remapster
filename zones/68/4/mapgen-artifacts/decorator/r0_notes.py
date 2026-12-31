import json
p='out/handoff.json'; d=json.load(open(p))
for e in d:
    if e['id']=='no-decor':
        e['text']=e['text'].replace("decor.svg is empty on purpose.","decor.svg holds only the red one-way arrow of way-down-arrow, on purpose.")
d.append({"id":"way-down-arrow-no-ledge","for":["reviewer"],"applies_to":{"box":[1036,918,1076,1000]},
"text":"The one-way arrow at (1056, 942) has no ledge under it on purpose, as way-down-arrow asks: the step lies a little further north, where the way has faded out. The arrow is at the smallest size, K 0.3, as the way is only about 16 px wide."})
json.dump(d,open(p,'w'),indent=2)
open('out/report.md','w').write('''# Decorator, map 68/4 (Aydeewa Subterrane), r0

Run for a regeneration ticket. One remark, no findings.

- **way-down-arrow**: done. A red one-way arrow (`rm-one-way`, K 0.3) stands in the way north to map 5 at (1056, 942), pointing north, its tail at about y 947 and its tip at about y 932. In the preview the red touches no wall. No ledge is drawn for it.
- **Water, landmarks, other decorations, stairs**: still none, as the game map draws none.
- **Labels**: unchanged. The two Wajaom Woodlands exits pass the label check. The passage to 68/5 has no name or brown arrow (E-04).

## Unsure

- The arrow is very small when the whole map is seen at once. The way is too narrow for a much larger one.
- From the last run: the west label could stand higher on one line; it keeps the two lines of the game map.
''')
