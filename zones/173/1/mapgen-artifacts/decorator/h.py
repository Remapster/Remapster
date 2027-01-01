import json
p='out/handoff.json'; h=json.load(open(p))
h.append({"id":"gallery-drop-arrows","for":["reviewer"],"applies_to":{"box":[366,1040,912,1214]},
"text":"Four small red arrows, as ticket-2026-12-31 asks: drop-gallery-west (380, 1187), drop-gallery-north (768, 1057), drop-gallery-south-west (772, 1118) and drop-gallery-south-east (896, 1120). My reading of E-09: the faces are sheer, 5 to 6 yalms, and no ramp joins hall and galleries. The steps at J-8 begin in the hall but lead out of it, to the tunnel that comes back to the south gallery by J-9 and I-10; that is a way round, as in Mount Zhayolm, not a ramp in the same hall. If you count those steps as the hall's own ramp, the four arrows go. The bridges' sides can be dropped from too, but have no arrows: they are only about 13 px wide."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Korroloka Tunnel, map 173/1, regeneration, round 0

Changed in this round:
- ticket-2026-12-31: checked, and it holds. Four small red arrows now point from the galleries down into the low hall: at C-9 (380, 1187), F-8 (768, 1057), F-9 (772, 1118) and G-9 (896, 1120). The edges there are sheer, 5 to 6 yalms high. The rock steps at J-8 lead out of the hall into the tunnel, which comes back to the south gallery by a long way round, so this is the drop in a tunnel of E-09, not the hall with its own ramp.

Remarks done in an earlier run, seen again in the new preview and left as they are:
- pools-pond-colour: the three pools of the spring cave have the pond colour.
- hall-steps: seven thin stair lines where the hall climbs east (J-8).
- giant-clam-stencil: the stencil stands with its foot at (722, 1303), 16 px wide, upright.

The ponds, the exit label and everything else are unchanged. There were no findings to answer.

Unsure of:
- Whether the steps at J-8 count as a ramp in the same hall. They begin in it. If the reviewer reads E-09 that way, the four arrows go.
- The sides of the two rock bridges can be dropped from as well. They have no arrows, as the bridges are only about 13 px wide and the arrows beside them tell the same.
- Map 173/2 is not in this sandbox, so the size of its arrows could not be compared. These are at 0.55 of the stencil.
- The lower drops further along the ledges, and the one at about (261, 1181) whose top nobody is known to reach, have no arrow of their own.
""")
