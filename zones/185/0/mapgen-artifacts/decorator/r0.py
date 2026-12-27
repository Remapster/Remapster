import json
p='out/labels.json'; d=json.load(open(p))
d['labels']=[l for l in d['labels'] if l['id'] not in('place.manor','stables')]
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
p='out/handoff.json'; h=json.load(open(p))
out=[]
for e in h:
    if e['id']=='manor-name-stays':
        e={"id":"manor-name-gone","for":["reviewer"],"applies_to":e['applies_to'],"text":"Count Caffaule's Manor has lost its name and leader (N-15): people enter it on the original, and its room is gone here. The forecourt, the porch and the steps to the shut door can still be walked and stay."}
        out.append(e)
        e={"id":"stables-name-gone","for":["reviewer"],"applies_to":{"box":[1085,1365,1195,1475]},"text":"Chocobo Stables has lost its name and leader (N-15). The original has a door and room 328 there; here the double door is shut (seen in 3D) and the data has no door and no room, only the dark inside as floor of its own, not joined to the street. The gold shape and the outline behind it stay, as the game map draws both."}
    elif e['id']=='auction-stays':
        e['text']="South Auction House keeps its name: it has no door and no room on the original either, so N-15 does not touch it. The plinth, the steps and the shuttered front are still there (seen in 3D). Its leader is the original's; it ends on the building, which has no floor, and crosses the lane beside it."
    elif e['id']=='shop-names-gone':
        e['text']=e['text'].replace('are left out with their leaders:','are left out with their leaders (N-15):')
    out.append(e)
out.append({"id":"nothing-behind-closings","for":["reviewer"],"text":"No stairs, decoration, name or arrow lies behind the four closings at Westgate, Eastgate, north of Victory Square and at the Residential Area (E-11). The tree at (1645, 590) stands on this side of the wall."})
json.dump(out,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
open('out/report.md','w').write("""# Decorator, 185/0, round r0

There were no findings and no feedback. The work is for the ticket (#350): E-11 and N-15.

## Changed

- Removed two more names with their leaders, because people enter these buildings on the original but not here (N-15): Count Caffaule's Manor and Chocobo Stables. Their shapes stay. The six shop, tavern and guild names went in the run before.

## Checked, nothing to change

- Behind the four closed ways (Westgate, Eastgate, north of Victory Square, Residential Area) there are no stairs, decorations, names or arrows. decor.svg is unchanged.
- The stairs at the old guild and at the manor's door lie on floor people can still walk, so they stay.
- The other 9 labels are the original's, unchanged. The map has no exit, so it has no exit label.

## Unsure

- Chocobo Stables: the data still has floor inside, but no door and no room, and the doors are shut. I read that as closed. If people can go in, the name should come back.
- South Auction House keeps its name: it has no door or room on the original either.
- The game map of this event prints no names; those that stay come from the original.
- The raised walkways with no way up that the surveyor asks about stay as drawn. No stairs of mine lead to them.
- `svgq.py labels` still reports Victory Square (1.2 px from the wall ends) and the slanted street names, and `svgq.py leaders` the auction house. All are as in the original.
""")
