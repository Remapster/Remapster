import json
p='out/handoff.json'; h=json.load(open(p)); d={e['id']:e for e in h}
d['open-air-pits']['text']="Six closed gaps inside the islands are open air with no walked floor below, so they are marked as pits: two on the north island, one on the west, two on the southwest, one on the southeast. W-12 names Promyvion as dark in the game, so they are brown, the large one of about 215 px too."
d['ruin']['text']="Only the walls that stand on the floor and stop people are drawn. The other long strips in the height map are beams on pillars that people walk under; the pillars and the wall pieces under about 12 yalms are left out (W-08). wall-8 runs through from 618,877 to 618,954 without an opening: the remark close-shut-ruin-door asks for it, as a door stands shut there. wall-9 is now part of it. The walkable floor runs on under the door."
d['spire-landmark'].update({'for':['decorator','reviewer'],'applies_to':{'box':[1055,725,1315,1045]},'text':"The Spire of Mea stands on this ground, its middle near 1184,896; the game map has a dark spot for it. The way from y 736 and the ground round the tower are ordinary floor of the North Island with one closed outline in full strength, by the remark spire-ground-plain-floor, though the data has no walkable floor there. Nothing is in context and nothing fades. The tower is the decorator's. The exit label and its arrow start on top of the tower's place: the label needs another spot, and the dungeon page wants no arrow here."})
h.insert(h.index(d['gates'])+1,{'id':'gate-spire','for':['decorator','reviewer'],'applies_to':{'box':[1160,726,1208,746]},'text':"Two short built walls, wall-15 and wall-16, with about 10 px open between them, by the remark spire-gate-side-walls. The exit z0k0 lies in this opening."})
h.append({'id':'small-gaps','for':['reviewer'],'applies_to':{'box':[1346,680,1364,695]},'text':"The small gap beside the pit wall-tba28e stays plain floor on purpose, and so does its twin at 1222,1132 to 1232,1140 beside wall-tecaa6. W-12 says so since 2026-12-30 (Akaden, Promyvion - Vahzl): a small gap that one can look through but nobody can fall into. See the answer to F001."})
json.dump(h,open(p,'w'),indent=2)
json.dump([{'id':'F001','reply':'refused','changed':[],'text':"Left as plain floor at both places. W-12 has a newer line from an editor (Akaden, 2026-12-30, Promyvion - Vahzl): \"A small gap that one can look through but nobody can fall into stays plain floor\", and the sheet shows this case, a pit with a small gap beside it, with the small one drawn as wrong. The finding is from 2026-12-27, before that line. The gap is there, as you say: the hole in the walkable floor is about 10 by 7 px, but the open part in the texture is only about 6 by 3 px, some 4 by 2 yalms. That nobody falls in is my reading from its size and from the likeness to Vahzl; the data does not prove it, and no unseen wall is listed there. If you know that people can fall in, send it back and I draw both."}],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write("""# Report: Promyvion - Mea, 20/0, round r0

A run for a regeneration ticket: three new remarks and one open finding. The rest of the drawing is as it was.

## Remarks

- **spire-ground-plain-floor**: done. floor-3, the way that faded out, is gone. floor-2 and the outline wall-tc3e02 run on through all the points of the remark, so the North Island has one closed outline round the way and the Spire.
- **spire-gate-side-walls**: done. Two short built walls at y 736, wall-15 and wall-16, with 10 px between their ends.
- **close-shut-ruin-door**: done. wall-8 now runs from 618,877 to 618,954; wall-9 went into it. The other walls of the ruin are untouched.

## Findings

- **F001**: refused, for both places. W-12 says since 2026-12-30 that a small gap nobody can fall into stays plain floor, with Promyvion - Vahzl as its example. The finding is older than that line.

## Moved or left out on purpose, as before

- The traced loops round grass and paving: no drop there.
- Beams on pillars, single pillars, tree trunks, bones and short wall pieces. The drops report still lists 32 of them.
- The small square outlines round the devices in the three round ends.
- Lines at three narrow necks are about 2 px further out, so that the way stays open to the eye.

## Unsure

- **The small gaps of F001**: that nobody can fall in is read from their size, not proved by the data.
- **The narrow tips** at about 843,403, 885,750, 978,826 and 460,1135 end in open air with no zone line in the data. They are closed.
- **The game map** shows only green stains and no outline, so the shapes come from the data, and round the Spire from the remark, which fits the texture.
""")
