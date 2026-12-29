import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The corridors and round rooms now have the width and shape of the walkable floor, all join, and all five passages are open. The drop in the north-east hall has its red arrow. Only the square ends of two ledges are left, a blemish for compose."
d['new']=[]
d['changes']=[
{"id":"F001","status":"open","why":"Looked at again: both ledges still end at full width and square at (866,1257) and (866,1303), with no taper. Nothing for a role to do, as the lines in drawing.svg are plain."},
{"id":"F002","status":"fixed","why":"All corridors are 18 px wide and the eight round rooms are full octagons 54 px across, on the floor of the data; their slanted sides run to the corridor mouths. The way narrows to 12 px only at the doors and hall doorways, and every wall joins."},
{"id":"F003","status":"fixed","why":"One arrow crosses ledge-t92829 at (1126,830) pointing west, tail on the high floor, head on the low one, clear of the walls. The west hall was asked for only if arrows fit there: its floor above the ledges is 7 to 15 px deep and the small arrow's tail needs about 28 px, so leaving them out is right."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 after the zone review, 275/3, Outer Ra'Kaznar [U1]

All 21 cells looked at. F002 and F003 are fixed, nothing new. F001 (low, compose) stays open: the two ramp ledges of the west hall still end square instead of in a point (W-10).

## Unsure

- **One-way drop in the north-east hall.** The arrow is drawn because the other maps of the zone have it at the same drop. That people can drop in there is still not tested in the game, as far as the handoffs say.
- **Drops in the west hall.** Its two side ledges have no arrow, though the zone review says the hall of 275/4 has them. The small arrow does not fit here: the floor above the ledges is 7 to 15 px deep and the tail needs about 28 px. An editor may want both halls alike.
- **Width of the corridors.** They now follow the walkable floor, as the zone review asked. The cartographer says the walls stand about 3 px further in on each side in the 3D view. My last report found the narrower drawing supported there, for one round room; the wider one matches the floor data and the game map.

## Looked at and left

- The drops the check lists without a line are those of the last review: the foot of the sunken part's bank, and small detail.
- The two closed terraces of the west hall and the tone steps in the climbing corridors: as in the last review, both are meant.
- The ways past the passages at (668,1144) and (860,837) are as narrow as their doors; in the 3D view a wide floor of the next map begins right behind them.
""")
