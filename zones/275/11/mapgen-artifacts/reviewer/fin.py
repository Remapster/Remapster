import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map shows the game map's four chambers, corridors and great hall with their true shapes. Every way is open, both passages run on and fade, and the walls join. Nothing to fix was found."
d['coverage']['F-9']="south corridor's first bend: walls join, the darker tone starts on the ramp down to -100 as H-02 has it; clean"
d['coverage']['G-9']="south corridor on the floor's edge, passage open at the door's width and fading; its tone is one shade darker as the floor lies lowest; clean"
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 275/11, Outer Ra'Kaznar [U1]

No findings. All 11 cells were looked at against the height map, the texture and the game map, and the hall in 3D.

Unsure of:

- **Hall wedges** (1076, 1024) and (1220, 1024): the game map leaves both out. The height map and the 3D view of the west one show the wall jutting out there, so I kept them as drawn.
- **Drops without a line**: the tool lists 12 in the hall, up to 3.1 yalms. They are the four small posts, narrow ornaments at the foot of the walls, and the slanted walls themselves, whose line runs just beside. I judged that none needs a ledge (W-05, W-08).
- **South corridor's tone**: it changes in one step on the ramp near (828, 1113). That follows H-02, but it is the only change of tone on the map, so it stands out a little.
""")
