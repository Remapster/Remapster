import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The halls, corridors, doors and passages are true to the data and easy to follow, and no label or landmark is missing. One thing is missing: the ledge at the foot of the bank round the lower north-west corner of the great hall, which stands up about 2.7 yalm there. The edge of the height tone beside it is also ragged."
d['coverage'].update({
"I-8":"corridors west and east of the hall open; the north wall of the great hall joins; the ledge missing in I-9 starts at this wall, at 1155,1082",
"J-8":"east wall of the ramp and north-east corner of the great hall join; way into the hall open",
"I-9":"great hall: no line at the 2.7 yalm face round the lower corner, and a ragged tone edge beside it; north-west door open",
"J-9":"east wall follows the slanted faces; way out to the last hall open",
"G-6":"west half of the hall with the roots; west passage to 275/9 open and fading; walls join. The 3 to 4 yalm drops listed at the roots are the small pit they fill, under 9 square yalms, so no line (W-08)"})
d['coverage']['G-8']+="; the drops listed at 895,1028 are the small pit the roots fill, no line needed (W-08)"
d['new']=[
{"role":"cartographer","cell":"I-9/c2","box":[1080,1080,1158,1158],"ids":["wall-85","wall-88","floor-84"],"severity":"medium","category":"missing",
"title":"No ledge at the foot of the bank in the great hall",
"text":"The lower north-west corner of the great hall (180 yalm) runs into the higher floor (190) with no line, so it looks as if people walk straight up. The handoff great-hall-bank says the bank is one even slope without a vertical face. It is not: its foot stands upright for about 2.7 yalm, and only above that does it slope, at about 48 degrees. `measure.py profile 1153 1120 1158 1120` reads 180.15 up to x 1154.8 and 182.91 at x 1155.0, and 1.1 yalm per yalm after it; the south arm reads the same at y 1155. In 3D the upright part shows in cross-section at the far wall: `mg view 275 6 --at 1148,1118 --yaw 0 --height 181.5 --fov 60`, right of the middle. That is over the 1 yalm people walk up, so W-05 asks for a ledge. That walkable.geojson covers the bank does not show that people can climb it: it is one flat outline, and both floors are also joined by the corridors. Right would be one built line along the foot, from the north wall (wall-85) at 1155,1082 down to 1155,1155 and west to the west wall (wall-88) at 1082,1155, as the traced wall-t651b4 has it there. Leave out that line's two short ends at 1146,1082 and 1082,1146, and the ornaments on the bank. The floor stays on both sides. If the data shows that people do climb this face, answer with where it shows that. Tell the decorator in the handoff, whose great-hall-bank note rests on the slope being walkable."},
{"role":"compose","cell":"I-9/c2","box":[1080,1080,1164,1164],"ids":["floor-84"],"severity":"low","category":"design",
"title":"Ragged edge of the height tone in the great hall",
"text":"The edge between the two height tones, near x 1160 and y 1160, has small scallops at about y 1104 and 1136 and at x 1104 and 1136. They follow ornaments that stick out of the bank, not the ground. It looks like a scan (M-02). Right would be a straight edge, best along the ledge at x 1155 and y 1155 once that is drawn, so that no strip of the lower tone lies on the upper side of it."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 275/6

The map is clean but for the bank in the great hall. Two findings: a missing ledge (cartographer, medium) and a ragged tone edge (compose, low).

## Unsure

- **Whether players can climb the bank.** The heights and the 3D view show an upright face of about 2.7 yalm at its foot, then a slope of about 48 degrees. The walkable data covers the bank, but as a flat outline it does not show whether people get up there. The game map draws nothing. Somebody who can walk there in the game could settle it.
- **A one-way arrow (E-09).** If people can drop down the bank and not get back up, one may belong there. It is not raised, because the data does not say so.
- **The passages to 275/9 (two) and 275/0.** The game map draws a wall at each; the data has an open arch, and the map follows the data. Whether the event keeps these doors shut is not known.

## Checked and found right

- Corridors are 12 px wide, narrower than on the game map: in 3D the walls stand there.
- The pits at the roots in two halls have no line: they are small, and the roots mostly fill them.
- No labels and no decoration: the game map has none but its title.
""")
