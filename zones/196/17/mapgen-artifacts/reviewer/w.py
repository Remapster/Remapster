import json
d={"format":"remapster-review-delta/1",
"summary":"The map is right and easy to follow: both caverns, the two tunnels and the open passage in the west stand where the data and the game map have them. The only fault is a low one: the south tunnel climbs about 24 yalm and its floor has one tone from end to end.",
"remarks":{},
"coverage":{
"G-7":"Outer wall closed and on the rock edge; pillar wall-402 in place. ledge-t7dee0 stands on a step of 1.2 to 1.4 yalm; its open north end (lint) is right, the step runs out there.",
"H-7":"Outer wall closed, three pillars and shed-east in place. ledge-tf0f3f and ledge-401 stand on steps of about 1.2 yalm; their open ends (lint) are right. The drops listed at (1014, 938) and (1035, 886) are carts and crates.",
"G-8":"South-west corner of the large cavern: wall clean, shed-west on its roof in the texture.",
"H-8":"Mouth of the large cavern, the tunnel and the top of the small cavern: open all the way, true width, walls join.",
"G-9":"Passage to 196/15 is open; the way runs on 34 px and fades out, as the game map has it.",
"H-9":"Small cavern and the tunnel round to the passage: walls clean, no wall across. The drop listed at (1040, 1084) is clutter. The climb shows in no tone, see the finding."},
"new":[{"role":"cartographer","cell":"H-9/a3","box":[960,1112,1064,1192],"ids":["floor-1"],"severity":"low","category":"design",
"title":"The climb of the south tunnel shows in no tone",
"text":"The tunnel rises from about 0 yalm at (1057, 1125) through 12 to 17 yalm at (992, 1175) to (992, 1140) and to about 24 yalm at the passage (960, 1120). In map.svg its floor is the same #eac883 at both ends and in the caverns. H-02 asks that a long ramp goes from shade to shade along its length, H-01 that higher floor is lighter. mg tone shows why: the heights are not set and run from -60.92 to 59.08, so one step of tone is 15 yalm. Right would be a tunnel that gets lighter towards the passage, with the caverns plain: try a lower highest height with mg tone, near the real top of 24.5. If mg does not allow that range, say so in the reply."}],
"changes":[]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 196/17

The map is right and easy to follow. One low finding: the south tunnel climbs about 24 yalm and shows it in no tone.

Unsure of:

- Whether `mg tone` accepts a range below its minimum of 120 yalm. If not, the flat tone comes from the tool, and the finding belongs to `compose`.
- Whether people can drop in from the map above through the opening in the ceiling at (992, 928). Nobody has checked it. Nothing is drawn there, and the floor is plain floor.
- The passage was judged on this map only; whether its line meets the one on map 196/15 was not compared.

I agree with the handoffs: no labels, no rail track, three ledges with an open end, and three listed drops that are carts, crates or clutter.
""")
