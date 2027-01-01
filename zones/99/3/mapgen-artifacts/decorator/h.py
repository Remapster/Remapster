import json
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']!='lamp-stands']
h.append({"id":"lamp-stands","for":["reviewer"],"applies_to":{"box":[1002,1129,1046,1174]},
"text":"The four small dots round the pool (lamp-stand-1 to -4) came in from the original. The game has them here too: the height map and the 3D views show four stone stands of about 6 yalm, each within about 1 px of its dot. lamp-stand-1 is 1 px higher than lamp-stand-2, as in the data. The game map does not draw them."})
json.dump(h,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Report, decorator, 99/3, r0 of the run for ticket-2026-12-31

No findings or remarks were open for this role. `decor.svg` and `labels.json` are unchanged from what this run started with.

- **Ticket (F002, ways past both passages)**: the cartographer's part. floor-2 and floor-5 have data-covered="no" in the drawing I was given. In my preview the sides of both ways are solid and fade out. No decor lies on them.
- **Lamp stands**: four dots round the pool, new from the original since my last run. Checked in the height map, the texture and 3D: the stands are in this zone too, at the same spots. Kept.
- **Stairs**: kept in both passages. My last run measured them in this zone's height map; I did not measure them again.
- **Pool**: kept as a pond, as on the original. The brief's water table says "no water: a filled shape", but the game map fills it with a greenish tone.
- **Pillars (rows 1 and 2 of the brief)**: the cartographer's round walls are enough, no decor added.
- **Labels**: none. The game map prints no name on this map, and there are no exits.

Unsure:
- The south passage has a short landing at y 1341 to 1345 (2.5 yalm, measured in the last run). The stair lines run on over it, as on the original; it is too short to show at 5 px between lines.
- The game map leaves out the pillars and the lamp stands. I agree with drawing both: the pillars are walked round, and the stands came with the original.
""")
