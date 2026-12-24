import json
p='out/review-delta.json'; d=json.load(open(p))
need="D-6 E-6 C-7 D-7 E-7 D-8 E-8".split()
d['coverage']={k:d['coverage'][k] for k in need}
d['new']=[]; d['remarks']={}
d['summary']="The one open fault is fixed: the bank beside the ramp to the Zeruhn Mines now has its line, and the way round it onto the ramp stays open. Nothing else in the drawing changed, and nothing new is wrong. The map reads well and follows the game map."
d['changes']=[{"id":"F015","status":"fixed","why":"wall-43 runs along the bank from 534,903 to 554,934 as one natural line, where the heights fall and the game map draws it. It joins wall-t986b7, and its north end tapers in the open, so the way onto the ramp is free."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r1 of 234/0, Bastok Mines

F015 is fixed: wall-43 draws the bank beside the ramp to the Zeruhn Mines. No new finding, none open.

lint calls the north end of wall-43 loose. It is free on purpose: people walk round it onto the ramp.

## Unsure of, as in r0, for the editors

- **Leaders.** Deegis's Armour, Boytz's Knickknacks and South Auction House cross more lines than N-11 allows. They run as on the game map, and I saw no better place for the names.
- **High ground.** The yard east of the Depot (8 yalm) and the lane west of it (up to 14) have the same tone as the street. Making them lighter would cost the darker tone of the Ore Street trench.
- **The stairwell in Ore Street** (I-6), a second way down, is hidden under gold by R-06. Players see only the ramp.
""")
