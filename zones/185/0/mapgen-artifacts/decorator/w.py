import json
def e(i,t,b=None,f=("reviewer",)):
    d={"id":i,"for":list(f),"text":t}
    if b: d["applies_to"]={"box":b}
    return d
h=[
e("shop-names-gone","Six labels of the original are left out with their leaders: Lion Springs Tavern, Helbort's Blades, Rosel's Armour Shop, Raimbroy's Grocery, Tanners' Guild and Taumila's Sundries. Their rooms are gone in this event and their doors are shut. The game map still shows the faint outlines of the rooms.",[172,650,1725,1130]),
e("names-from-original","The game map of this event prints no place names, only the title. The labels that stay are the original's, as an event has the names of the place it copies. 'gamemap: printed at' in their notes means the original's game map."),
e("manor-name-stays","Count Caffaule's Manor keeps its name although its interior is gone: it is a place label, and the forecourt, the porch and the steps to the shut door are still there.",[100,630,445,860]),
e("auction-stays","South Auction House stays: the plinth, the steps and the counter windows are still there, now shuttered (seen in 3D). Its leader is the original's; it ends on the building, which has no floor, and crosses the lane beside it.",[1010,1160,1295,1310]),
e("victory-label-as-original","The label Victory Square lies on the stairs, 1.2 px from the wall ends. That is as in the original, and no place of the difference table touches it, so it was not moved.",[1055,985,1250,1035]),
e("new-ground-no-decor","The places with new or gone ground (D-8, I-11, K-7, H-11, D-6) need no decor. At D-8 the flight of the old guild stairwell is still there and stays drawn. At I-11 the new ground is inside the gold stable. At K-7 and D-6 it is a strip at the house front, under or beside the walkway. H-11 is the small niche the cartographer names."),
]
json.dump(h,open("out/handoff.json","w"),indent=1,ensure_ascii=False)
open("out/report.md","w").write("""# Decorator, 185/0, round r0

There were no findings and no feedback.

## Changed

- Removed six labels with their leaders, because their rooms are gone here: Lion Springs Tavern, Helbort's Blades, Rosel's Armour Shop, Raimbroy's Grocery, Tanners' Guild, Taumila's Sundries.
- Removed 17 empty groups from decor.svg: the 16 rooms and the way to the Residential Area. Nothing was drawn in them.

No exit label is there, as the map has no exit. All other decor and the other 11 labels are the original's, unchanged. The stairs at the old guild and at the manor's door are still in the data, so they stay.

## Unsure

- The game map of this event prints no names. I kept the names of all places that still exist.
- Count Caffaule's Manor stays as the name of the forecourt; the house itself is shut.
- South Auction House stays, though its counter windows are shuttered.
- `svgq.py labels` still reports Victory Square (1.2 px from the wall ends) and `svgq.py leaders` the auction house's leader. Both are as in the original.
""")
