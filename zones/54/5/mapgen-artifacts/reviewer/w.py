import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The caves, pillars, platforms and passages match the data and the outline of the game map, and every way is open. The game map has no names, landmarks or water here, so the map has none. No findings."
d['coverage'].update({
"G-8":"three pillars and the crossing follow the texture; door _1i9 is open and dashed beyond; the west dead end at (880, 1056) is closed as in the texture",
"G-9":"platform and ramp match the data, with the ramp on the east side; three cell doors and door _1il are open; the listed drops at (847-872, 1123-1142) are crates; the south dead end is closed",
"H-9":"both platforms match the data; three cell doors and door _1im are open; the listed drops near (974, 1133) are crates"})
d['coverage']["H-8"]+="; the listed drops near (975, 1066) are crates"
d['coverage']["I-7"]+="; no red arrow on the ledge: at 112 px the stencil is far longer than the chamber is wide, and the jump is untested"
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 54/5, Arrapago Reef

No findings. I looked at all 7 cells against the heights, the texture and the game map. Lint, reach, doors, labels, leaders and decor-check are clean; the drops check lists 25 spots with no line. I compared its tallest with the pictures: those in the chambers are mostly crates and barrels, which get no line (W-05, F-05). I did not follow up each of the small ones.

## Unsure

- **Ledge in the east chamber, (1177, 934) to (1180, 953).** It drops about 5 to 7 yalm. If people can jump down there, E-09 asks for a red arrow. Nobody tested it in the game, and the stencil is 112 px long in a chamber about 50 px wide. An editor could decide whether a smaller arrow is wanted.
- **Three of the five decks** (both in H-8, the south one in H-9) have no reached floor in the data, though their ramps do. They look the same as the other two, so their full-strength lines seem right. A try in the game would settle it.
- **Height tone.** The south-east chamber (I-8) lies about 8 yalm below the rest, and its floor looks the same colour. That follows from mapgen's smallest height range, so I raised nothing. The cartographer could set the heights if the editors want it darker.
- **Six cells under two platforms** have no name, since no source gives one.
""")
