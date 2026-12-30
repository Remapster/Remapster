import json
p='out/handoff.json'; h=json.load(open(p)); b={e['id']:e for e in h}
e=b['auction-hall']
e['text']=("Remark auction-hall-no-floor: the floor and the back line of the hall are out; the house is one gold building, for the decorator to draw. This takes the place of remark auction-hall, "
"on the word of Akaden that Bev quotes in it. The porch's floor ends on the front of the gold: "
"(640,955) (646,968) (647,982) (644,992) (655,1005) (662,1022) (667,1040) (668,1056) (665,1074) (660,1090) (653,1103) (645,1112) (647,1122) (646,1132) (640,1144). "
"No wall is drawn along it: the gold's outline has to lie on it. Until then the porch has an edge without a line. No counter is needed.")
b['round-shops']['text']=("The three round shops: the piece on floor-L1 is the whole roof level, with the terrace (height 16.4) in front and the round upper room behind it. The curved ledge is the terrace's front, over the street-level shop. "
"On the river side wall-tcfad3 runs exactly on each gold circle, radius 27 px round (784,1275), (730,1330) and (676,1385): keep the circles there, so that the two lines fall together. On the terrace side the circle alone is the wall. The two dark slots beside each stair are drops to the river.")
h.append({"id":"auction-strip","for":["decorator","reviewer"],"meant":True,"applies_to":{"box":[548,945,650,1154]},
"text":"Remarks auction-strip-north and auction-strip-south: a low wall closes the strip round the back of the auction house at each end (wall-21, wall-22). The floor between them is cut off on purpose."})
h.append({"id":"crossing-gates","for":["decorator","reviewer"],"applies_to":{"box":[1012,746,1100,918]},
"text":"Remarks crossing-gate-north and crossing-gate-south: wall-23 to wall-26 are the edges beside the two stairs of the crossing. Their free ends at the stairs, x 1040 and x 1073, are meant; the stairs between them stay open."})
json.dump(h,open(p,'w'),indent=2)
json.dump([{"id":"F053","reply":"fixed","text":"wall-tcfad3 now follows each circle as true arcs of radius 27 px round (784,1275), (730,1330) and (676,1385), and the straight parts end on the circles. The floors under it follow the same line. The gold circles are not in my preview, so the overlap with them is still to be seen.","changed":["wall-tcfad3","floor-8","floor-9","floor-10","floor-11"]}],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write("""# Bastok Markets 235/0, cartographer, round r0 (regeneration ticket)

I went on from the last drawing and changed only what the new remarks and F053 ask for.

## Remarks
- crossing-gate-north, crossing-gate-south: done. Four built walls beside the two stairs, at the points given (wall-23 to wall-26). The stairs stay open from x 1040 to x 1073, and the floor is as it was.
- auction-strip-north, auction-strip-south: done. One short wall across each end of the strip (wall-21, wall-22).
- auction-hall-no-floor: done. The floor inside the house and the line at x 606 (wall-t64e6c) are out. The porch's floor ends at the round front, at x 668 in the middle. The porch, the steps and the walls round the house are as they were.
- auction-hall (2026-12-16): no longer followed, see Unsure.

## Finding
- F053: fixed. wall-tcfad3 runs on the three circles as arcs of radius 27 px.

## On purpose
- The front of the auction house has no wall: the outline of the decorator's gold is its line.
- `svgq reach` finds the strip behind the auction house cut off. The two strip remarks ask for that; the handoff marks it as meant.
- `svgq lint` lists the four free ends of the gates at the stairs. They are meant.
- No room outlines and no door gaps (R-06), so `svgq doors` lists all 14 doors as having no line, as before.
- The road to Port Bastok starts at y 400 (E-02), so F010 is met only in part, as before.

## Unsure
- auction-hall and auction-hall-no-floor disagree, and both stand in the feedback. The first is Akaden's, the second Bev's, and Bev ranks below an editor. I followed the second because it quotes a newer word of Akaden, and R-06 says the same. I have that word only through Bev: an editor may want to confirm it and take the old remark out.
- The porch's front is read from the game map, to about 1 or 2 px.
- As before: whether R-06 also covers the street-level part of the three round shops; the land lines behind the West Gate, which follow the game map more than the data.
- The drops check still lists six short places with no line, the same ones as before this round.
""")
