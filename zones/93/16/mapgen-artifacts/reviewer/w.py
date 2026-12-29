import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The cave follows the data: one arena, the round chamber and its tunnels, with all four passages and the three door openings open. The upper terrace edges are drawn as ledges, but the equally steep fronts of the terraces below them have no line. Everything else is clean, and the game map has no name or landmark that is missing here."
d['coverage'].update({
 "H-8":"walls, both pillars and the opening to the round chamber are right; ledge-1 stands on a real drop and its free end is meant; the front of the lower north terrace has no line (finding). The other drops listed here are hoist parts, boulders and rock feet, no ledges",
 "I-8":"north-east passage open, pillar wall-3 right; ledge-2 stands on a real drop and its free end is meant; the front of the lower east terrace has no line (finding). The strip at (1123,1064) is too close to the wall for a line of its own",
 "H-9":"south wall closed along the rock, south passage open and dashed past the cut; the rubble heap is left out as on the game map",
 "I-9":"only the arena's south-east corner, follows the data; the hoist deck is left as floor, as the game map shows none"})
d['new']=[{"role":"cartographer","cell":"H-8/c2","box":[1040,995,1056,1005],"ids":["ledge-1","ledge-2"],
"severity":"medium","category":"missing","title":"The steep fronts of the two lower terraces have no ledge",
"text":"W-05 asks for a line at every drop of about 1 yalm or more that people cannot walk up. ledge-1 and ledge-2 mark the upper terrace edges, but the fronts of the lower terraces under them have none. The handoff terrace-foot calls that slope mostly about 45 degrees. That holds for the flanks, not for the fronts: the north one falls from 1.4 to -0.8 yalm within 1 px (0.6 yalm) at (1050,1001) to (1050,1002), the east one from 1.4 to -0.8 within 1 px at (1111,1050) to (1110,1050), both over 70 degrees. That is as steep and as high as the drop at ledge-2 (3.6 to 1.5 within about 1 px at (1117,1049)), and it is the first face a player on the arena floor runs into. Right would be one short natural line along each front, ending in the open where the flank gets gentler: in the north roughly from (1043,999) by (1047,1000) and (1049,1002) to (1054,1002); in the east roughly from (1113,1043) by (1111,1047) and (1110,1050) to (1111,1054). Take the exact course from the heights. ledge-1 and ledge-2 stay as they are, and the gentle flanks stay without a line. Also in: I-8."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 93/16, Ruhotz Silvermines

One finding, medium, for the cartographer: the steep fronts of the two lower rock terraces in the arena (H-8, I-8) have no ledge.

What I am unsure of:

- Whether players can climb the terrace fronts. The walkable floor runs over them without a break, but it does so at `ledge-1` and `ledge-2` too. I went by the steepness, over 70 degrees at the fronts. If an editor knows that people walk up there, the finding falls, and the two drawn ledges should be looked at again as well.
- The two hoist decks and the rubble heap are left out because the game map does not draw them (T-06). They are large, and an editor may want them as landmarks. I raised nothing.
- The two ledges are short and look a little like stray strokes on the whole map. They stand on real drops, so I left them.
""")
