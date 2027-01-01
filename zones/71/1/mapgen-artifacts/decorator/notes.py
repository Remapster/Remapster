import json
ids=[f'stand-{n}{s}' for n in ('nw','n','ne','sw','s','se') for s in ('','-fill')]
json.dump([{"id":"F008","reply":"fixed","text":"The wall wall-ta79d1 is whole again. Each stand is now two shapes: a paper fill that ends exactly at the wall's inner edge (y 948.5 in the north, y 1099.5 in the south), and the brown outline, whose sides end 1 px before it, so that their round ends just touch the wall. Seen at zoom 16, no brown and no paper lies on the wall, and no strip of floor shows between stand and wall. Only the rounding of the line ends leaves a speck under 1 px at the outer corners. Place, width and depth are as before.","changed":ids}],open('out/replies.json','w'),indent=2)
p='out/handoff.json'; h=json.load(open(p))
h.append({"id":"stand-two-shapes","for":["reviewer"],"text":"Each of the six stands is a fill (stand-nw-fill and so on) and an outline (stand-nw and so on). The half px in their ends is meant: the inner edge of the 3 px wall lies at y 948.5 and y 1099.5 (F008).","applies_to":{"box":[963,945,1085,1103]}})
json.dump(h,open(p,'w'),indent=2)
open('out/report.md','w').write("""# Decorator's report, map 71/1 (The Colosseum), r0 of the regeneration ticket

There was no feedback for the decorator. One finding, F008, answered in `replies.json`.

## Changed in this round
- F008, also named in the ticket: the sides of the six stands no longer lie on the arena's wall. Each stand now has a fill of its own that ends at the wall's inner edge, and an outline whose round ends just touch it. Place, width and depth are as before.

## As before
- The four fire stands, and the exit label "Aht Urhgan Whitegate" with its arrow.
- No water, stairs or trees: the map has none.
- The gate piers of the ticket are the cartographer's. They are in the floorplan, and nothing of the decor touches them.

## Unsure of
- The link of the exit label is zone 50, from an earlier session's own knowledge: no file here gives the number. Please compare it with 71/2.
- 71/2 cannot be seen from here. If its stands end on the wall in the same way, they need the same change, so that both maps match.
- The stands cover floor under the awnings that people can walk on. The game map does the same.
""")
