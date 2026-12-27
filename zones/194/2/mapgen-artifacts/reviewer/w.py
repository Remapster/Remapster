import json
p='out/review-delta.json'
d=json.load(open(p))
d['summary']="The map matches the data and the game map: both wings, the middle chamber, the 14 cells and the south exit are where they belong, and every spot can be reached. The rooms north of the west wing, which the game map leaves out, are drawn from the data. The one finding is the name Lilac Tower, which the game map prints under its title and this map lacks."
d['coverage'].update({
 "G-5":"round chamber and its corridor stand where the data has them; the domed machine is two circles with paper inside, and the steps on the north side are drawn; the flagged drops are the flanks of the machine, which has its outline, so no ledge is needed",
 "G-6":"square room, wing, pillar and both cells match the data; doors _5e8, _5ek and _5el are open; _5e0 shows about 1 px wider on each side than the door, too little to matter; the free wall ends and the drops flagged beside them are the platforms' step sides, which is right",
 "H-6":"west stairs and middle chamber match the data and the game map; door _neo is rightly shut, as no floor lies behind it and the game map has a closed wall; the middle platform is open at its steps",
 "G-7":"four cells, each open at its door; walls join; the 1 yalm drops flagged at the cells are only 1 px long at the edge of a low step, no ledge needed",
 "H-7":"south stairs run on past the exit and fade out before the cross hall, as on the game map; the two drops flagged along the stairs are the sides of the flight against its walls; arrow and name stand clear and where the game map has them",
 "I-6":"east stairs, wing, platform and two cells match the data and the game map; doors _5em and _5en are open; walls join",
 "J-6":"pillar, platform with its steps and two cells are right; doors _5eo and _5ep are open; the east wall is closed as on the game map",
 "I-7":"two cells, open at doors _5et and _5es; walls join, nothing missing",
 "J-7":"two cells, open at doors _5er and _5eq; walls join, nothing missing"})
d['new']=[{"role":"data","cell":"H-2/b1","box":[960,195,1088,235],"ids":["title.line"],"severity":"low","category":"missing",
 "title":"The name Lilac Tower is missing under the title",
 "text":"The game map prints ~Lilac Tower~ under its title banner, as the name of this whole map. The finished map has only Map #2 there, so the name is nowhere on it. Right would be Lilac Tower in the line under the title, in place of Map #2 or with it; which of the two is for the editors to settle. It is no label for a spot on the map, so the decorator was right to leave it out of labels.json."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of map 194/2

The map matches the data and the game map. All 9 cells were looked at; there is one finding, a low one for `data`.

## Unsure

- **Lilac Tower.** The game map prints this name under its title; the finished map has only "Map #2". The style guide does not say what belongs in that line, so the editors have to settle it.
- **North rooms.** The game map shows a closed wall where door _5e0 is. The rooms behind it are in the data as walkable floor, so I took them as right. The data here does not show whether players can open that door.
- **Door _5e0.** Its opening shows about 9 px wide, the door is 7.3 px. The difference is about 1 px on each side, so I raised no finding.
- **Height tone.** The middle chamber lies 8 yalm above the wings and the south corridor climbs to 16, but the floor looks almost the same everywhere. That follows the rule that a map with little height hardly changes colour, so I raised no finding.
""")
