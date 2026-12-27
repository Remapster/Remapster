import json
C="cartographer";R="reviewer"
h=[
("hall-walls-no-line",[C,R],"The wall lines miss the outlines of the three large halls, the east chamber and most of the corridors between them; no tracing setting tried and no cut height that still shows the floor brings them. Draw them from the edge of the floor in the texture and height pictures: the walls stand straight on it. All are built walls.",[212,192,288,272]),
("west-hall-terraces",[C,R],"The west hall has two raised terraces, at 72 yalm, north and south of a lower way at 68: a drop of about 4 yalm. The game map draws both edges, along x 245 and along y 229 and 235. The wall lines do not show them; the height picture does. The edge is slightly wavy in the data. No stairs or ramp up to the terraces were seen.",[229,213,246,251]),
("sealed-stubs",[C,R],"Six short corridor ends (boxes 224,214,230,218; 230,250,234,256; 256,198,262,202; 278,192,282,198; 262,266,266,272; 282,262,288,266) lie behind the unbroken walls of the halls. Of the three looked at in 3D, the hall wall is closed at the two where it was in view (north and east), and the far end opens on nothing at the two where that was (north and west). The game map does not draw them. Their floor and side lines show in the trim, but the hall walls have no opening there. Whether to draw them pale (F-03) or leave them out is for the cartographer and reviewer to settle.",[224,192,288,272]),
("hidden-chamber",[C,R],"The chamber at 258-270, 226-238 and the narrow way to it from the west hall are not on the game map. The object at the hall end is named kakusido, 'hidden door' in Japanese, and the way looks closed from both sides in 3D. The brief lists no door there. It is walkable floor in the data, with a pedestal in the middle. It has no opening to the east chamber.",[251,226,270,238]),
("not-floor",[R],"Taken as no floor: mouldings about 4 yalm up the walls, and the tops of candle stands and pedestals. All upper-level pieces the brief lists (P19 to P279) are of these kinds: draw none of them as a bridge or bar.",[212,192,288,272]),
("east-passage",[C],"At x 288 the floor ends straight where the data was cut: the passage to map 3. It goes on east. Leave it open.",[285,230,288,234]),
]
json.dump([{"id":i,"for":f,"text":t,"applies_to":{"box":b}} for i,f,t,b in h],open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Surveyor's report, map 162/4 (Castle Zvahl Keep), r0

## The trim
One trim, `keep`: no walkable floor lies over other floor, so one shows the whole map.
- `cut` above 3 yalm: the ceilings and upper walls.
- Three `notfloor` boxes: mouldings high on the walls, and tops of candle stands and pedestals. They held the whole-floor share at 97.2%, under the 98% asked.

Cover passes: 99.87% of the target, 99.84% of all floor. No patch of floor is missing from the picture.

## Remarks and findings
None in this round.

## What the game map draws
Nothing it draws is removed. The data has two things it leaves out: a hidden chamber (`hidden-chamber`) and six sealed corridor ends (`sealed-stubs`).

## Unsure of
- Wall lines: 20 only. The outlines of the large halls and the terrace edges are missing. I tried cuts from 0.3 to 12 yalm and ten tracing settings; none gave the hall outlines. The defaults stay, and the cartographer has to draw these from the floor's edge (`hall-walls-no-line`, `west-hall-terraces`).
- Sealed corridor ends: the cover counts 109 square map units of floor as unreached, which matches the size of the six; I did not confirm it piece by piece. I looked at three of the six in 3D, and saw the closed hall wall at two.
- How people get up to the two terraces: I saw no stairs or ramp.
- Whether the hidden chamber's door opens in the game.
""")
