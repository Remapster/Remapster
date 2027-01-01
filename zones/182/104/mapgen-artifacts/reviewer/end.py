import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="A clean, readable map: one winding way of five arenas joined by four long flights of stairs, closed all round, as the data has no exit. Both changes the ticket asked for are there: the rim of the basin shows as floor, and the plants of the conflux arena stand on their sand. No new finding."
d['remarks']={"decorator:ticket-2026-12-31":"followed"}
d['new']=[]
d['changes']=[
 {"id":"F001","status":"fixed","why":"The fill is gone: the rim has the colour of the floor round it up to wall-2, and basin.rim-edge is still its thin outline. Water and fountain are unchanged. wall-2 at full width is fine: W-12 has the edge of such a hollow as a closed wall line, and it shows that nobody walks into the water."},
 {"id":"F002","status":"fixed","why":"bush.conflux lies on the sand but for a few tips, and tree.conflux has its foot at the west edge of the sand, as the finding allowed. Both are clear of the wall and of rock.edge."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 182/104, Walk of Echoes (regeneration ticket)

The map is clean: 46 cells looked at, no new finding, F001 and F002 fixed. The remark ticket-2026-12-31 is followed in both parts.

## Routes

The map has no exit and no passage, so the walk starts at the conflux and goes up the one way there is.

- Conflux arena to west arena, by J-11, I-10, H-10, G-10, F-10: open all along, stairs readable. Tree and bush now stand on or at the edge of their sand. The rock on the edge meets the wall on both sides, no gap.
- West arena to garden arena, by F-10, G-9, H-9, I-9, J-9: open; the dip in the north wall at F-9 is the broken parapet and reads as closed.
- Garden arena to fountain arena, by J-8, I-7, H-7, G-7, F-7: open; the sand reads as planted ground. The rim of the basin now reads as floor, the water as closed.
- Fountain arena to top arena, by F-7, G-6, H-6, I-6, J-6: open, stairs readable.
- The five broken stairs (E-5, E-8, H-5, K-5, K-9): each ends at an uneven closing line. The data has no exit there and an unseen wall at two of them (E-8, H-5), so closed is right.
- No game map to lay beside this one.

## Checks

- drops lists 6 places of 1.2 yalm, all at the corners of the basin: the small stone buttresses on its rim. They are posts, which W-05 leaves without a line.
- decor-check lists 15 landmarks on a wall line: towers, spires and the rock stand there on purpose, and the walls stay closed.
- lint, reach, doors, labels and leaders have nothing to raise.

## Unsure

- wall-2, the edge of the basin, is a full wall line. W-12 asks for that, S-04 has a thin edge for basins. I left it as it is; an editor may prefer the thin one.
- The rim of the basin: the data says people walk on it; nobody has tried it in the game.
- The free rock at J-11: the floor data runs under it. An earlier session saw solid rock in the 3D view, so the ring stays.
- The scenery platforms in the void are left out, as the data has no floor there (F-04). Whether they should be shown pale is for an editor.
""")
print(len(d['coverage']))
