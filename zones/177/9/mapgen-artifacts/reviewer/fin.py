import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is now drawn as the rock it is: natural ground and walls, with only the tiled disc in the north-east hall as laid floor. Every way, the passage and all five doors are open, and the stair lines meet the moved walls. What is left is the even tone of the long stairs, which only compose can change."
c=d['coverage']
c['I-6']+="; the three 1.1 yalm drops finish lists are the feet of the free columns, no ledge needed"
c['G-10']="west leg and bend of the stairs: natural walls, the stair lines reach them on both sides and none sticks out; the drop finish lists here is the outer face of the vault; even tone, see the finding for compose"
c['H-10']="east leg and bend of the stairs: natural walls, joined to the corridor; the stair lines reach them; the drop finish lists here is the outer face of the vault; even tone, see the finding for compose"
d['new']=[{"role":"compose","cell":"G-10/c2","box":[879,1216,1041,1297],"ids":["floor-1"],"severity":"low","category":"design",
"title":"A long climb that is open to other floor gets no shades",
"text":"The stairs climb 16 yalm, from -16 at (1024, 1216) to 0 at (896, 1216), and have the same tone all the way. H-02 asks that a long climb goes from shade to shade along its length. This follows from F001, which the cartographer could not solve: they report that compose gives each area between walls one tone, that the stairs are open to the halls, and that no setting of `mg tone` and no floor piece of its own changed the colour. Right would be that compose shades a long climb by its height also where it is open to other floor. The cartographer expects two steps along the flight then, with --main -16 --highest 14. Also in: H-10."}]
d['changes']=[
{"id":"F001","status":"accepted","why":"The cartographer tried the lowest highest point the range allows and a floor piece of its own, and neither changed the tone; a wall across the way would be wrong. The drawing is right as it is. The stairs still have one tone, so the point goes on to compose as a new finding."},
{"id":"F002","status":"fixed","why":"All 21 walls are natural and the floor and the way past the passage are natural ground; only the tiled disc, floor-3, is laid floor, and it lies on the disc in the texture. The door _mx2 narrows at the rock neck without the two short pieces. The doors and the passage are open, and the stair lines meet the walls. I compared with this map's data only, not with 177/5 or 177/6."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of 177/9, Ve'Lugannon Palace, after the zone review

All 14 cells looked at again. F002 is fixed, F001 is accepted. One new low finding, for compose. Nothing is open for a role.

In my first review I passed the floor and walls as built. That was wrong: the ground is rock, and the zone review found it (F002).

What I am unsure of:

- **Tone on the stairs.** That neither `mg tone` nor a separate floor piece changes it is what the cartographer reports; I did not repeat the tests. Whether compose should shade such a climb is for the editors.
- **One hand with 177/5 and 177/6.** I have only this map here, so I could not compare how far the walls are simplified.
- **Halls.** compose's uneven line makes the three halls a little less round than on the game map. They still read as round halls, so I raised nothing.
""")
