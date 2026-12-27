import json
p='out/handoff.json'; h=json.load(open(p))
i=[e['id'] for e in h].index('ramps-no-stairs')
h[i]={"id":"stairs-in-passages","for":["reviewer"],"applies_to":{"box":[832,1112,1088,1384]},
"text":"Both passages have stairs, taken over from the original as it is now on master. The game has them here too: measured along the way, the floor rises in steps of 0.2 to 0.5 yalm at x 837 to 887 (west passage), and at x 1086 to 1060, y 1318 to 1371 and x 1049 to 1026 (south passage), and 3D views show the treads. The drawn lines are 5 px apart, so there are fewer lines than steps (F-08). This replaces the earlier entry ramps-no-stairs, which was wrong: the texture shows no lines from above, and that was taken for a ramp."}
json.dump(h,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Report, decorator, 99/3, r0 of the regeneration run

No remarks and no findings were open for this role. Decor and labels are unchanged from what this run started with.

- **Stairs**: the original gained stairs in both passages on master, and they are in this map. They are right here too: the height map rises in steps of 0.2 to 0.5 yalm along the same stretches, and 3D views show the treads. My last report called these ways ramps; that was wrong, and its handoff entry is replaced by `stairs-in-passages`.
- **Pool**: kept as a pond, as on the original. The brief's water table says "no water: a filled shape", but the game map fills it with a greenish tone.
- **Pillars (rows 1 and 2 of the brief)**: the cartographer's round walls are enough, no decor added.
- **Labels**: none. The game map prints no name on this map, and there are no exits.

Unsure:
- The south passage has a short landing at y 1341 to 1345 (2.5 yalm). The stair lines run on over it, as on the original; it is too short to show at 5 px between lines.
- The game map leaves the two pillars out. I agree with drawing them, since players walk round them.
""")
