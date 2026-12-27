import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="All seven findings are fixed and nothing new came with the changes. The crossing has its solid strip in the south, West Gate its court, and Goldsmiths' Guild a leader that no longer runs through the town. The ways are open and the names clear; I have nothing more to raise."
d['new']=[]
w={"F001":"the strip lies along the terrace wall with outline and paper colour, as on the game map, and the water starts at its south side",
"F002":"the edge of the court runs from the cliff line to the south-east tower and joins both, as on the game map",
"F003":"terrace-wall starts on the corner and the water ends along it, no bare edge left",
"F004":"the line ends on the tower's outline at a clear angle, the stub and the sliver are gone; not carrying it round the west end is fine, there is no room",
"F005":"only the two sides of the pipe bridge come out of the circle",
"F006":"the bend is 20 px outside the wall and the leader crosses the wall in a straight piece",
"F007":"the leader crosses its own shop and the edges of the channel, then plain land; it keeps clear of the strip, the bay wall and the lower Residential Area, and reads better than before"}
d['changes']=[dict(id=k,status="fixed",why=v) for k,v in w.items()]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r1 of 87/0, Bastok Markets [S]

The 64 cells of this review looked at. All 7 findings are fixed, no new ones.

## What I am unsure of

- **Kulatz Bridge**: the brief says nobody reaches it, the cartographer drew it as open. I agree with the cartographer: homepoint_1 stands on it and the heights show a way down from the square. I judged this from the pictures and did not test it in the game.
- **The strip south of the crossing**: the data has only a slab and a parapet there. The rest of its shape rests on the game map, where a shop symbol hides its middle.
- **The court outside West Gate**: its edge comes from the game map only.
- **Tents**: in this zone the game map still shows houses where the data has tents. The decorator drew the tents in gold, and I left that as it is.
- **Gold Street** has the smallest label type and is faint. I found no room for a larger one.

## Checks that flag something I did not raise

- Doors _2f3 and _2f4 have no line: they lie inside the gold auction house.
- The Metalworks leader ends on no floor: there is none inside its walls.
- The drops listed beside walked floor that I went through are roof and wall edges of shops, tents and the auction house. I did not follow up every line of the list.
- The loose ends are ends of low walls and ledges beside openings, as in the texture. The two narrow gaps at the crane decks are true to the data.
- decor-check lists landmarks that lie over walls on purpose, now also the new strip.
""")
