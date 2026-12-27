import json
p='out/handoff.json';h=json.load(open(p))
e=[x for x in h if x['id']=='cells-under-decks'][0]
e['text']="Room 579 is six cells, three under each of two decks, about 3 yalm below the deck. The deck is one open floor from its front edge to the cave wall. The solid front with its three door gaps is the room's outline; the back walls and partitions are covered lines on walls-hidden, cut into short pieces on purpose so that compose draws them thin and faint and not as crumbs of dashes. So svgq room finds almost none of the room's floor inside its outline. The floor there has the deck's colour. Each door has a few small steps outside it, too small to draw."
json.dump(h,open(p,'w'),indent=1)
json.dump([{"id":"F001","reply":"fixed","text":"The back walls and inner partitions of the cells are now short covered lines on walls-hidden, which compose draws at 2 px and well under half strength. The deck reads as one floor from front edge to cave wall. Deck edges, ramp sides (ledge-2, ledge-3) and the solid fronts stay, and all six doors are open. The front pieces between the doors now have their true width, about 3 px, so the door gaps are 3 px too. Compose and the doors check accept this. One side effect: the outlines floor-8 and floor-9 no longer enclose the cells, so svgq room reports about 1 % of the room's floor inside them.","changed":["floor-8","floor-9"]+[f"wall-{n}" for n in range(6,16)]}],open('out/replies.json','w'),indent=1)
p='out/report.md';s=open(p).read()
s=s.replace("# Report: 54/8, round r0\n\nFirst drawing. No feedback and no findings to answer.","# Report: 54/8, round r1\n\nF001, fixed: the back walls and partitions of the six cells are now faint covered lines under the decks. The fronts keep their solid line and three door gaps each. Nothing else changed since r0.")
a="- The cells are solid lines, though they lie under a deck. R-04 speaks of rooms under rooms only.\n"
assert a in s
s=s.replace(a,"- The outlines of the cells are only their fronts and sides now, so `svgq room 579` finds about 1 % of the floor inside.\n")
open(p,'w').write(s)
