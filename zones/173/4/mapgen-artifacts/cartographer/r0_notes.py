import json
p='out/handoff.json'; h=json.load(open(p))
i=[e['id'] for e in h].index('chasm-pits')
h[i]={"id":"chasm-ponds","for":["decorator","reviewer"],"applies_to":{"box":[1000,896,1050,1026]},"text":"wall-1 at (1022,935) and wall-2 at (1026,986) are the edges of two ponds, not pits (hollows-with-water, W-12): the floor data has deep water at the bottom of both. Decorator: fill each with the pond colour, rm-f-pond (S-03), right up to its line. The outlines are wall-1: 1018,917 1029,917 1035,929 1034,942 1037,948 1032,952 1015,952 1006,937 1009,923; wall-2: 1018,968 1030,968 1041,979 1041,987 1039,998 1032,1002 1019,1003 1013,995 1014,980 1011,972. compose no longer fills them. This takes back the older handoffs chasm-pits (cartographer) and chasm (surveyor), which call them dry pits or holes and ask for no fill. On purpose (pit-meets-wall) the chamber walls end on the rims, at (1009,923), (1029,917), (1019,1003) and (1039,998): behind the ponds is a steep bank and no floor, though the walkable data has some there. The only way past is the ground between the two ponds. The cleft running on under the rock to the north and south is not drawn; the brief's hollows at (1032,901) and (1016,1020) are that cleft."}
json.dump(h,open(p,'w'),indent=2)
open('out/report.md','w').write("""# Korroloka Tunnel, 173/4, round r0 for the regeneration ticket

Both new remarks are done. The rest of the drawing is as it was.

Changed:
- **hollows-with-water**: `wall-1` (H-7) and `wall-2` (H-8) no longer carry the pit mark, so compose leaves them unfilled. Their lines keep their place and size, with no floor inside. The handoff asks the decorator for the pond colour and takes back the older notes about dry pits.
- **pit-meets-wall**: the chamber walls now end on the far rims, in the north at (1009,923) and (1029,917), in the south at (1019,1003) and (1039,998). The floor behind the rims is gone. The only way past is between the two ponds. The south wall `wall-t39aa9` is in two pieces for this; the new one is `wall-t39aa9.1`.

Checks: lint, reach and doors are OK. The drops check lists two places at the east end, near (1415,955) and (1429,959), up to 1.4 yalms. They are at the coral shelf there, which has no outline on purpose; I did not look at them again this round.

Left as it is, on purpose:
- The two passages end at y 910 and y 800, where the game map ends them.
- The two upper floor pieces at (704,1129) and (904,930) are flowers and coral branches, so no bridge is drawn.
- Not drawn: the high burrows, the ends of the cleft under the rock, coral shelves and small plants.

Unsure of:
- The two ponds keep the full wall line, as the remark asks, while the 23 shallow pools have the thin water edge. Both are water now, so the difference may be noticed.
- Two of the four joints were a choice: at (1009,923) and (1039,998) the wall meets the side of the rim, not its far corner, so that no narrow nook of floor stays beside it.
- S-04 gives the edges of ponds inside the floor to the decorator; those of the 23 pools stay in this drawing since F002.
- At the south pools `wall-10` and `wall-14` the water covers a narrow rock bank, up to 9 px wide, to meet the wall.
""")
