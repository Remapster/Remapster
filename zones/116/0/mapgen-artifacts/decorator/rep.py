p='out/report.md'; s=open(p).read()
s=s.replace("- Lake Tepokalipuka stands beside the lake, not where the game map prints it with a leader.\n","")
s=s.replace("# Decorator, map 116/0, rounds r0 and r1\n\n","""# Decorator, map 116/0

## This run (regeneration ticket: names of waters, sea to the edge)
There were no remarks and no findings to answer.
- **Names of waters**: Pamtam Straits, Zanbibi River, Nompipi River and Lake Tepokalipuka stand at the positions of `water-names.json`, with its line breaks.
- **Windurst Woods**: the exit's name moved under its arrow. It stood 5 px below the new place of the lake's name.
- **Sea**: its west end now follows the shore line the cartographer drew on to (64,1841); before, the water lay over a strip of land there. It goes on under its name to the west, south and east edge of the map; compose fades it.
- Towers, hills, roads, rivers and ponds are as they were.

Unsure:
- Lake Tepokalipuka is about 135 px from its lake and has no leader, though the game map has one. N-08 wants none.
- The label check still reports the grid line y 1344 at that name. It runs between the two lines of the name and touches no letter, so the given position stays.

# Earlier run of 2026-12-23, rounds r0 and r1

""")
open(p,'w').write(s)
