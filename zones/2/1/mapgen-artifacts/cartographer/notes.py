import json
h=json.load(open('out/handoff.json'))
bays=[('bay-h7','H-7','wall-48',[930,910,1012,962]),('bay-h8','H-8','wall-49',[938,972,980,1016]),('bay-g9','G-9','wall-50',[903,1123,952,1171]),('bay-h9','H-9','wall-51',[969,1133,1043,1213])]
for i,c,w,b in bays:
    h.append({"id":i,"for":["decorator","reviewer"],"meant":True,"applies_to":{"box":b},"text":f"For F008: the bay at {c} is ground nobody can reach (F-03). It keeps its floor, its own line {w} is pale, and the landing's wall crosses its neck at full strength. No opening is missing there."})
h.append({"id":"bay-j9","for":["editor","reviewer"],"applies_to":{"box":[1250,1166,1304,1246]},"text":"F009, open: the bay north of the South Landing's pier is still drawn open. The data has it out of reach, the game map gives it the landing's floor colour, so F-03 leaves it to an editor. Can people walk in from the landing at about (1258,1238)? If not, a wall goes across that neck and the bay's own lines turn pale."})
h.append({"id":"corner-i9","for":["decorator","reviewer"],"applies_to":{"box":[1128,1174,1152,1204]},"text":"For F007 the river's shore wall-8 now ends on wall-26 in one corner at (1138,1193); before, they met at (1135,1184). The water has to follow the lines there."})
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([
{"id":"F008","reply":"fixed","text":"A wall at full strength now closes each of the four necks: (935,946) to (944,958), (943,983) to (956,976), (906,1138) to (917,1130) and (999,1200) to (1008,1210). They follow the end of the reached floor and the rock in the height map, so some ends lie a few px from the ones you gave. wall-20, wall-21 and wall-23 run on across the necks as one line each. The bays keep their floor; their own lines are wall-48 to wall-51, with data-unreached.","changed":["wall-20","wall-21","wall-23","wall-48","wall-49","wall-50","wall-51","floor-1","floor-3","floor-4"]},
{"id":"F007","reply":"fixed","text":"The hook is gone. wall-26 has one corner at (1138,1193) and goes on to (1148,1200), wall-8 ends on that corner, and floor-5 follows. The eyelet no longer shows in the preview. The water is the decorator's; the handoff names the spot.","changed":["wall-8","wall-26","floor-5"]}],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write("""# Carpenters' Landing, map 2/1: cartographer

## Round r0, third run
- F008: done. The four bays at H-7, H-8, G-9 and H-9 are closed at their necks by the landing's wall. They keep their floor, and their own lines are pale, as ground nobody can reach (F-03).
- F007: done. The river's shore and the landing meet at I-9 in one plain corner; the tiny loop is gone.
- The regeneration ticket names three spots on this map. (1025,1176) and (977,933) are closed with F008. (1282,1209) is not: see below. Its fourth spot is on map 2.
- river-course and east-bank-strips: followed in the last run, and left as they were.

## For an editor
- F009, the bay at J-9 (1282,1209): still drawn open. The data has it out of reach, but the game map gives it the same floor colour as the landing. Where the two disagree, F-03 leaves it to an editor. If it is closed, it gets the same treatment as the other four.

## Unchanged
- Everything else: the landings, piers, knolls, the ledge, the tunnels, the exits, the river and its islands.
- Left out as before: the barges, floating logs, log piles, and slopes over 15 yalms.

## The checks
- `svgq.py finish` still lists points. The loose ends are the river's open ends and the ledge's end. The two doors belong to the barges. The four closed bays are named in the handoff as meant. It lists 294 drops with no line beside walked floor; I did not go through them again in this run.
- I looked at the preview of the whole map before the change, and after it at the western landings and the north part of the South Landing.

## Unsure
- The neck at H-9: no unseen wall crosses it. The line stands where the reached floor ends, among steep rock.
- Whether the islands and far banks are really out of reach; the data does not settle it. If people can walk there, they need floor again.
- North of y 608 the river follows this game map alone. It should be compared with map 2/2.
- The closed tunnel ends at (784,1044) and (724,1140). The game map seems to leave them open, but the data has no exit there.
""")
