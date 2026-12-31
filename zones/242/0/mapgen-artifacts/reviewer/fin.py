import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The basement is true to the data and reads well: hall, terrace, paved way and winding stairs are easy to tell apart. One spot misleads: at K-10 the top of the stairs, the only way to the Ground Floor, ends at a dashed line and seems to join the terrace, which lies 26 yalms lower. The rest is clean."
d['new']=[
{"role":"cartographer","cell":"K-10/c1","box":[1379,1190,1482,1240],"ids":["wall-1","floor-4","wall-tba19b"],"severity":"medium","category":"readability",
"title":"The top of the stairs does not read as the way on, and seems to join the terrace",
"text":"From px 1445 to 1478 at y 1228 the light floor of the terrace strip meets the light floor of the stairs, with only the dashes of wall-1 between them. A player on the terrace would think they can step onto the stairs there. In 3D the strip ends at a solid wall; the terrace is at about -30, the stairs at about -4. From px 1379 to 1445 the stairs run against bare paper inside the root's foot, so nothing shows that this is the way to the Ground Floor. In 3D the steps go on north at full width. What right looks like: E-02 asks for a short piece of the way past a passage, at least 32 px, fading at its open end. Here it goes north from the cut, over what lies below, with its two sides as walls going on, and the lines of the terrace and the root's foot under it are covered (F-07). Your handoff stairs-end says a trial could not be read. If a second trial fails too, keep the stairs open but make the end of the terrace strip read as closed, and say in the handoff what you tried. Also in: L-10, K-9."},
{"role":"cartographer","cell":"G-13/b1","box":[563,840,1486,1690],"ids":["floor-4"],"severity":"low","category":"design",
"title":"The long climb of the stairs shows in one step of tone only",
"text":"The stairs climb from about -30 to -4, but their tone changes once, near px 860,1610 (G-12, G-13). H-02 has a long ramp go from shade to shade along its length. mg tone shows why: no height is set, so one step of tone is 15 yalms and the lightest tone lies at 28.81, far above this map. Try a highest point near the top of the stairs, about -4, with the main floor left as it is, and look whether the climb and the difference between stairs and terrace at K-10 read better."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 242/0, Heavens Tower, Basement

Two findings: one medium (the top of the stairs at K-10), one low (the tone of the stairs).

## Routes

- Terrace to the Ground Floor: from H-7 by F-7, E-9, E-11, G-13, I-13 and K-11 to K-10. Clear up to the top; there the end does not read as the way on. Raised.
- Terrace strip to its south end: from J-7 by K-7 and L-8 to L-10. The picture suggests a step onto the stairs at K-10; in 3D a solid wall stands there. Raised with the first.
- Terrace to the hall: from H-7 by the round step (H-8) and the paved way to H-12. Open. The way ends at the south mound, as in 3D.
- Paved way to both halves of the hall: west by G-10 to F-9, east by I-10 to J-8. No line along the way, as its kerb is under 1 yalm.
- Hall to the root: from I-10 to J-9 and K-9. People walk under the fork between the two feet; the thin lines of the fork are the overhead part.

## Checks

- lint, reach, doors, labels, leaders and decor-check found nothing.
- drops lists eight short spots of 1.5 yalms, 11.7 yalms in all. The ones I compared with the pictures lie at trees and a cut stone; none is a ledge of the ground.
- There is no game map, so landmarks were compared with the texture and 3D views only.

## Unsure

- The root: its fork is drawn in solid thin lines over floor people walk on. With the two feet it can be recognised, so I raised nothing, but a player might take the lines for an edge. Its course is the decorator's estimate.
- Ponds: the brief lists water in K-9, J-11 and E-10. These are the insides of the root's foot and of two brick mounds, which look solid from outside in 3D. I agree with leaving the water out; W-12 taken literally would ask for it, so an editor may want to decide.
- The green of the planters and round beds: M-04 names farms, not planters. I left it.
- The passage 'door m6q4' in the middle of the stairs (K-11): I saw no door in the pictures and agree with drawing none.
""")
