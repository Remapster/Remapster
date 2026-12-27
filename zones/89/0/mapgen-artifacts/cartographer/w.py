import json
r=[
("F001","fixed","The west wall now ends at 727,668 and the north wall at 734,664, 8 px apart, so about 5 px of floor show between the strokes. The two dashed sides start at those ends.",["wall-tf6c5e","wall-22","wall-813","floor-6","floor-1"]),
("F002","partly","All nine holes now follow the ponds' curve about 1 px further out. Where two ponds lie only 1 to 3 px apart there is no room for that on both sides: the holes stop near the middle there, about 1 px apart, so that the ponds do not run together, and a little of the edge line can stay covered at those spots.",["floor-1"]),
("F004","fixed","Drawn as a closed built outline, 866 to 880 by 1270 to 1278, with no floor inside. The cliff's wall ends on its two sides: wall-2 at the east, and its western part, now wall-964, at the west. The stair is plain floor and is named in the handoff; the lean-to is left out.",["wall-960","wall-2","wall-964","floor-1"]),
("F005","fixed","Laid floor runs round the house, with a built line at its edge. It is open at the steps: at the north end of the west side, where the 3D view shows them, and in the middle of the east side. The house is now drawn at its walls, not its roof, and the porch is 2 to 3 px larger to the south and about 2 px to the north than in the data, or the lines would hide its floor.",["floor-30","wall-961","wall-962","wall-t7e819","floor-1"]),
("F006","fixed","The deck is laid floor from x 742 to 763, and both edges run its whole length. It stays 9 px wide, against about 7 in the data, so that it is open between the edges.",["floor-31","wall-902","wall-915"])]
json.dump([dict(id=a,reply=b,text=c,changed=d) for a,b,c,d in r],open('out/replies.json','w'),indent=1)
s=open('out/report.md').read()
s=s.replace("# Grauberg [S], map 89/0, round r0\n\nThe first drawing of this map. No findings and no feedback were open.","""# Grauberg [S], map 89/0, round r1

## This round
- F001: the cave's mouth in Witchfire Glen is about 5 px clear.
- F002: the nine pond holes are about 1 px wider, along the curve. Partly: between ponds 1 to 3 px apart there is no room for the full width.
- F004: the second hut, at the north wall of the south field, is drawn.
- F005: the hut's porch is laid floor with a built edge, open at both steps.
- F006: the bridge's deck is laid floor, and its edges are as long as the deck.
- The brief's new remarks are this role's own from r0 and asked for no change.

# The whole drawing""")
s=s.replace("- Remarks guntower and hut: closed built outlines.","- Remarks guntower and hut, and the second hut: closed built outlines.")
s=s.replace("- Remark east-water:","- The hut's porch is drawn 2 to 3 px larger north and south than in the data, and the bridge about 2 px wider, so that their floor shows between the lines.\n- Remark east-water:")
s=s.replace("can enter the hut.","can enter the two huts.")
open('out/report.md','w').write(s)
