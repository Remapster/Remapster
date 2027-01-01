import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id']!='arch-stays']
h.append({"id":"arch-stays","for":["cartographer","reviewer"],"text":"On remark ticket-2026-12-31: the pale cross at H-6 and I-6 is the natural rock arch overhead (floor-5, wall-6 to wall-9), not a change of ground. Seen from the floor looking up, its four legs stand against the sky. Please keep its outlines. The texture map and the 3D pictures show only earth, grass and bushes on the floor under it, no skeleton, so none is drawn there. The skeletons of this map lie at H-10 and H-11 and are drawn.","applies_to":{"box":[968,652,1160,888]}})
json.dump(h,open(p,'w'),indent=2)
open('out/report.md','w').write('''# Boneyard Gully (8/0), decorator, r0 of the ticket run

Nothing in `decor.svg` or `labels.json` changed in this run.

## The remark ticket-2026-12-31

Checked first, as it asks. Neither part holds in the northern arena, so the map stays as it is there.

- **The pale cross (H-6, I-6) is no change of ground.** It is a natural rock arch with four legs, high over the floor. The 3D picture looking straight up shows it against the sky, and the one from the south shows people can walk under it. The texture and height maps do not show it, because the gully trim cuts it away. They show no cross on the ground either: only earth with patches of grass, and a shallow hollow. Its outlines are the cartographer's (wall-6 to wall-9) and should stay.
- **No skeletons lie in this arena.** The texture map at zoom 4 and 3D pictures from five spots in and beside it show earth, grass and bushes, and no bones. None are drawn there.
- **This map's skeletons lie farther south**, at H-10 and H-11, and were drawn already.

## What the decor has, from the earlier run

- Two half-buried giant skeletons (H-10, H-11), six palms for the eight tall plants (G-10 to I-11), two flat cracks in the ground (G-8, J-9), ten trees on the cliffs round the northern arena.
- The exit to Attohwa Chasm, with its arrow at the end of the drawn tunnel.
- No water, stairs or red arrows: the data has no water and no drops, and there is no game map.

## Unsure

- The finished maps 8/101 and 8/102 are not in my folder. I could not compare the style of their skeletons with the two here (Z-01), nor see whether they have such an arch.
- The arch is drawn as a light floor piece and can be taken for a pattern on the ground, as the remark shows. Whether it should look different is for the cartographer and the editors.
- What the door _081 at G-8 is in the game. It is not marked.
- The south-east tunnel ends with no exit in the data, so it has no name.
- The arch, the bones and the plants have no names, as no file here gives any.
''')
