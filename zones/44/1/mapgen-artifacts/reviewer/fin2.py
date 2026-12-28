import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="All findings of the last review and of the zone review are dealt with. The beaches run out softly, the islets are lighter, the glades are whole and the mountains stand apart. One low point is left for compose: the water pales inside its two mouths."
w={
"F001":("fixed","wall-120 is a closed outline of its own, with water between it and the shore; wall-109 and water.bay follow the shore south of it without a gap."),
"F002":("fixed","All eight islets, and the new wall-120, have lighter lines; the coast keeps its full strength."),
"F003":("fixed","All six ends of the three beaches now run to the rock at a slant, with the floor's edge along the line. The small corners of sand this takes away do not matter."),
"F004":("fixed","The two sides of the inlet stand clearly apart, the end is a small bend and the water fills it."),
"F005":("fixed","The feet of mountain.main and mountain.east stand side by side with bare paper between them, and hill.west is clear of both."),
"F006":("fixed","The frond of palm.10 ends clear of wall-106; palm.18 and palm.25 are clear of the lines too."),
"F007":("fixed","The same eight outlines as in F002, all lighter now."),
"F008":("fixed","All sixteen outlines are gone and the floor under them is whole and of one tone. The brief lists the boulder tops under Not floor, with no outline. Whether they stop a player was not checked in the game; the report says so."),
"F009":("accepted","The decorator has done their part: the water goes on past both mouths and widens, and the middle of the north mouth has its full colour. What is left comes from the fade that compose adds, and is a new finding for compose."),
}
d['changes']=[dict(id=k,status=s,why=y) for k,(s,y) in w.items()]
d['new']=[dict(role='compose',cell='H-6/d2',box=[948,690,1098,800],ids=['water.bay'],severity='low',category='design',
 title='The water pales inside its two mouths',
 text="In the north mouth the water thins toward both ends of the coast, so the islet wall-116 stands partly in the fade, and past the mouth the colour gets stronger again. In the west mouth it is paler between the two shores than beyond them. S-05 asks for full colour along the coast and in a narrow strait. By the decorator's reply to F009, compose fades about 60 px in from every water edge without a shore line, and the shore lines end at the mouths; a wider shape did not change it. Right would be full colour between the two shores, and a fade only beyond them. Also in: H-5, I-6, G-6, E-9, E-10.")]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 after the zone review, map 44/1

All 31 cells were looked at. Eight of the nine open findings are fixed, and F009 is accepted. One new finding, low, for compose: the water pales inside its two mouths.

## Unsure

- Boulders (F008): their outlines are gone, as on 44/2 by the zone review. The floor data has no hole there, but the height map shows sides of about 1.5 to 4 yalm, more than people can walk up. If they do stop a player, the larger ones may be worth showing, on both maps. Nobody has checked this in the game.
- South channel: the floor still runs across a strip of very shallow water, as on the game map. Nobody has checked in the game that people can wade across.
- 44/2 cannot be seen from here, so I could not compare the water at the mouths with it.

## Checks

- Lint names the same six loose ends as before: the open coast in the north and west, and the open steps of the pier.
- Drops now also counts places at the boulders, as their outlines are gone. I did not look at each line it prints.
- Reach names one island without a way in. The map has no exit, so that is right.
""")
print(len(d['coverage']))
