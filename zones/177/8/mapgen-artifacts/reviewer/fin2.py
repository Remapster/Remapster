import json
p='out/review-delta.json';d=json.load(open(p))
d['coverage'].update({"I-9":"south-east hall closed, new neck at (1088,1152) joins it, north neck open","J-9":"east tip of the south-east hall, unchanged"})
d['summary']="The map is clear and complete, and all five open findings are fixed: the middle chamber has its true width, the small rooms are crosses, the four doorways of the halls are narrow, the way to 177/1 fades out before the hall, and no wall joint shows in a straight wall. Nothing new was found; every door is open and every wall joins."
d['changes']=[
{"id":"F001","status":"fixed","why":"The sides run at x 1002 and x 1046, where the flat floor at -16 yalm ends in the height map, and join the slanted sides; the coffer still stands on the floor."},
{"id":"F002","status":"fixed","why":"No dark spot shows in the middle of a straight wall at normal size; all ten joints lie at corners."},
{"id":"F003","status":"fixed","why":"All eight small rooms are crosses with four short arms along the traced walls, and their doors are open at the same places and width."},
{"id":"F004","status":"fixed","why":"The floor and both walls fade out together past the edge and are gone before the hall; the hall's wall is whole."},
{"id":"F005","status":"fixed","why":"All four doorways are necks 12 px wide between the posts of the texture map, closed on both sides. The necks to the north-south corridors stay at 20 px: that is the width between their walls, and the posts there stand out by only about 4 px (1.2 yalm), a jog W-07 leaves out."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of the second loop, map 177/8

All five open findings are fixed. No new finding.

What I am unsure of:

- **Necks to the north-south corridors (G-7, I-7, G-9, I-9).** The cartographer asked. They are 20 px wide between their walls, while the posts at their ends leave about 12 px. I left them at 20 px, as the posts stand out by only about 1.2 yalm. An editor may want them as narrow as the four doorways to the north and south corridors.
- **Likeness to the other maps.** I see only 177/8 here, so I could not hold the crosses, the necks and the fading way against 177/2, 177/3 and 177/7. The zone review can.
- **Tone of the ramp (G-6, H-6).** It climbs 16 yalm in one tone, because one step of tone is 15 yalm in compose's settings. No finding, but an editor may want it from shade to shade (H-02).
""")
