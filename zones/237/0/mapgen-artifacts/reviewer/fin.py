import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="A clear map, close to the game map, on which every place can be reached and read. The three new remarks are drawn: the step of the deck is closed beside both stairs, and the dot of Cid's Lab lies free in the lab. Nothing new is wrong; the hull's curve is smooth now."
d['remarks']={k:"followed" for k in("cartographer:deck-step-north","cartographer:deck-step-south","decorator:cid-dot")}
d['new']=[]
d['changes']=[{"id":"F006","status":"fixed","why":"In map.svg the hull's round end is now cut into many short pieces and reads as a smooth curve at normal size and at zoom 2."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Report, review r0 of map 237/0

The three remarks of the ticket are drawn. No new findings, and F006 (the hull's cornered curve) is fixed.

- **deck-step-north, deck-step-south:** wall-23 to wall-26 stand on x 1342 on both sides of the two stairs and join the wall walk's line and the President's Office. The stairs are open between them, as in the heights and on the game map.
- **cid-dot:** the dot is at (938,1027), clear of every line. The leader runs straight along y 1027, through the lab's door.

## Routes

- Exit to Bastok Markets, entrance hall, main hall (H-8, G-8, F-8): open all the way; the dashed lines read as the storey under the lab.
- Main hall to the Blacksmiths' Guild, the Cermet Refinery and the Darksteel Forge (F-7, G-7, G-9): each door open.
- Main hall by the two lifts to the walkways, then to Cid's Lab, the Gunpowder Room and the Craftsmen's Eatery (G-8, G-7, G-9): open, and both doorways of the platform before the lab show.
- Walkways by the stairs to the deck, the consulates and the Presidential Aide's Office (H-8, I-7, I-9): open.
- Deck to the President's Office, and by the stairs at J-7 and J-9 to the Cannonries (J-8, K-7, K-9): the step is closed beside the stairs, so only the stairs read as the way up.

## Unsure of, for the editors

- **Green water in the great cannon's channel (H-8, I-8).** It is new on this map and follows W-12, as the floor data has deep water there. The game map shows none, and the 3D view shows bare paving, which by W-12 proves nothing. The cartographer asks the same in handoff channel-water. If it is dry in the game, it is a pit.
- **Lifts without a label.** E-10 asks for "Elevator", but by the decorator's measure the word does not fit in the hall. I raised no finding.
- **Exit arrow.** The corridor is open at both ends and only the south one has the arrow. The data does not say which end is meant.

## Checks

- reach: the ways it calls closed by ink are where the wall walks and ramps end at a gold building, which hides what is in it (R-06). The islands are those that handoffs call meant.
- doors: those without a line are under gold or at the lifts. The line through _6l5 is the dashed wall of the storey below.
- lint: the loose ends and stubs are the step walls at the stairs, the sides of the President's steps, the banner walls and the corridor's open ends.
- leaders: the dots lie inside the drawn rooms; the data floor of those rooms is only slivers.
- decor-check: the cannon and the furnace lie on their own edges, as meant.
""")
