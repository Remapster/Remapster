import json
h=json.load(open('out/handoff.json'))
h=[e for e in h if e['id'] not in('no-water-in-pits','decor-empty')]
h.append({"id":"corner-ponds-filled","for":["reviewer"],"text":"The four hollows in the chamber corners are ponds: each is filled with rm-f-pond, on the same points as the cartographer's closed lines wall-1 to wall-4, which are their edge. So the fills have no edge line of their own. The game map shows no colour there; the remark hollows-with-water asks for the ponds. This takes back the older entry no-water-in-pits.","applies_to":{"box":[838,1094,1260,1318]}})
h.append({"id":"decor-only-ponds","for":["reviewer"],"text":"decor.svg holds only the four ponds, on purpose: the game map shows no landmark, building or decoration, and its only names are the two exits. The passage to map 212/2 has no label (E-04). The four boulders wall-6 to wall-9 stay bare paper.","applies_to":{"sub_area":"tunnel"}})
json.dump(h,open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write('''# Gustav Tunnel, map 212/1: decorator, r0

A run for a regeneration ticket. There were no remarks and no findings for the decorator.

- **Water**: new. The four hollows in the chamber corners (J-9, H-9, G-10, G-9) are filled with the pond colour, as the remark hollows-with-water and the cartographer's handoff corner-ponds ask. Each fill has the points of the cartographer's closed line, which stays as the edge. The last run left them without water.
- **Labels**: unchanged. The game map names only the two exits, Valkurm Dunes and Cape Teriggan; both stand where it prints them.
- **Boulders**: the four new outlines stay bare paper, with nothing of mine in them.
- **Landmarks and decorations**: none. The game map draws none.
- **Stairs**: none. The heights along the climbs at H-8/I-8 and J-8, sampled again, rise evenly, so they are ramps.
- **Passage to map 212/2**: no label, as E-04 asks.

The label, decor and reach checks are clean, and I looked at the preview of the whole tunnel.

## Unsure

- The rock bands on the climbs are lines across the climb in the texture, which F-08 takes for stairs. I went by the measured heights.
- A patch of rock at (1321,988) in J-8, about 12 px across, has no outline. It rises gradually from the west by about 2 yalms, so I take it for a low mound (W-08), not a boulder. I did not look at it closely in 3D.
''')
