import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The cave follows the data, with all four passages and the three door openings open. The steep fronts of the two lower terraces now have their ledges, so every rock edge in the arena that needs a line has one, but for the spots left out for good reason. What is left is one blemish: the blunt north end of ledge-4."
d['coverage'].update({
"I-8":"ledge-4 now runs along the steep front of the lower east terrace, clear of ledge-2 and the pillar wall-3; its north end is blunt where it should taper (low finding). The north-east passage is open",
"I-9":"unchanged: the arena's south-east corner follows the data"})
d['new']=[{"role":"compose","cell":"I-8/a3","box":[1108,1041,1115,1048],"ids":["ledge-4"],"severity":"low","category":"design",
"title":"The north end of ledge-4 is blunt",
"text":"W-10 asks that a line ending in the open tapers to a point. The south end of ledge-4 does, its north end at (1112,1044) stays at full width with a round end. It lies about 6 px from the corner of the pillar wall-3 at (1107,1041), and an end that near counts as meeting the other line, though a clear strip of floor lies between them. Right would be a tapered end there too. The course of ledge-4 is right and should not move for this."}]
d['changes']=[{"id":"F001","status":"fixed","why":"ledge-3 and ledge-4 run along the steep fronts of the two lower terraces where the heights drop, keep clear of the other lines, and end where the flanks get gentler"}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r1 of map 93/16, Ruhotz Silvermines

F001 is fixed: `ledge-3` and `ledge-4` mark the steep fronts of the two lower terraces. One new finding, low, for compose: the north end of `ledge-4` is blunt, because the pillar beside it is so near that the end counts as meeting it.

What I am unsure of:

- Whether players can climb the terrace edges. The walkable floor runs over all four ledges without a break; they are drawn because the ground there is so steep. If an editor knows that people walk up, all four should go.
- The two hoist decks and the rubble heap are left out because the game map does not draw them (T-06). They are large, and an editor may want them as landmarks. I raised nothing.
- On the whole map the four short ledges look a little like stray strokes. They stand on real drops, so I left them.
""")
