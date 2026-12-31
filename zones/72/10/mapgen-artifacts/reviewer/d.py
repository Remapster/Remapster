import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map is clean and reads at once: from Caedarva Mire down the corridor and its stairs to the hall with its three teleporter platforms. The red arrow is gone, the ledge is whole, and the platforms have their stencil as asked. No findings; whether the low part of the hall gets paler lines is a question for an editor (F-03)."
d['remarks']={"decorator:no-drop-low-hall":"followed","decorator:platform-stencil":"followed"}
d['coverage'].update({
"H-8":"teleporter-l and teleporter-j stand upright at (982,1066) and (1066,1066), 20 px, clear of the walls. The doorway at door _202 is open at its true width between wall-7 and wall-8, so the flag of the doors check is none. ledge-te43c2 is whole and in full colour, with no arrow. The 1 yalm drops the drops check lists here are the platforms' own steps, which people walk up.",
"G-9":"Bare paper; nothing in the data or on the game map here.",
"H-9":"teleporter-south stands at (1024,1093) on the round tongue, clear of the ledge. The low part of the hall is out of reach since nobody can drop there, but the game map colours it as floor like the rest of the hall: only one of the two conditions of F-03 holds, so an editor decides on paler lines. It is flat floor inside the hall, no raised ground, so its floor stays. The 1 yalm drops at the south wall are the sills of the arches, at the drawn wall.",
"I-9":"Only the tip of the hall's south-east corner reaches the edge of this cell; wall-9 and wall-t95597 meet there. The rest is bare paper, as on the game map."})
d['changes']=[{"id":"F002","status":"fixed","why":"The red arrow is gone with its light border; ledge-te43c2, wall-t95597 and the pillar wall-ta004d have their full colour."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write('''# Review r0, third loop, map 72/10

No findings. Both changed remarks are followed: the red arrow in the hall is gone and the ledge is whole (no-drop-low-hall); the three platforms are the stencil teleporter-aht-urhgan, 20 px, at the middles asked for (platform-stencil). F002 stays fixed.

## Routes

- Caedarva Mire to the hall, by G-7, H-7, H-8: open through all four doorways; the stairs read as stairs. The reach check calls the exit shut only because its zone line is wider than the true doorway.
- Hall to the side teleporters, H-8: free floor all round both platforms.
- Hall to the south teleporter on the round tongue, H-8, H-9: open from the north.
- Upper hall to the low south part, H-8, H-9: closed by the ledge from wall to wall, as in the game. No way in is known from anywhere else either.

## What I am unsure of

- **For an editor: should the low south part of the hall have paler lines (F-03)?** Nobody reaches it: an unseen wall stands along the whole ledge. But the game map gives it the same floor colour as the upper hall. F-03 leaves the case where only one of the two holds to an editor, so I raised nothing. If yes, the cartographer marks wall-tc3dc1, wall-t95597, wall-9 and the pillars wall-t854ff and wall-ta004d; the ledge belongs to the reached floor and stays full. The same hall may be on other maps of the zone (72/9), which I cannot see here.
- **The marker map_to_k**, set by hand at (1030, 1131), lies in that low part. I take it for the south teleporter's, set inexactly like the two others, and not for a way in.
- **The two pillars** nearly fill with their own lines. They are over the limit of W-08 and stay.
''')
