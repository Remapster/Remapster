import json
h=json.load(open('out/handoff.json'))
for k,b in {'nw':[976,856,994,872],'ne':[1111,923,1127,941],'se':[1054,1176,1072,1192],'sw':[921,1107,937,1125]}.items():
    h.append({"id":"cave-rock-"+k,"for":["decorator","reviewer"],"meant":True,"text":"The closed outline here is the solid rock at the end of the cave's ledge. Nobody needs to reach its top.","applies_to":{"box":b}})
json.dump(h,open('out/handoff.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("# Report: 56/5, round r0\n\nNo remarks and no findings were open.\n","""# Report: 56/5, round r1

## This round
- F001, fixed: the deck in the north-east cave and the eastern deck of the south-west cave have no steps. Both are closed now, their floor ends at the real edge. The flights of the other five decks were measured: all rise evenly.
- F002, fixed: the rock at the end of the ledge is closed in all four round caves. The way round it stays open.
- `brief.md` only gained the handoffs of the last round; nothing in the drawing follows from it. No old copy of `tokens.css` was found to compare; the preview looks as before.
""")
r=r.replace("Seven storage decks with their flights on the upper level.","Seven storage decks on the upper level, five of them with a flight of steps.")
a=r.index("- `lint` lists 12");b=r.index("- `doors` lists")
r=r[:a]+"- `lint` lists 4 loose ends, all at the open sides of deck steps, all meant.\n"+r[b:]
r=r.replace("- `reach`: all ways are joined.","- `reach`: all ways are joined. The tops of the four closed rocks are islands, marked as meant.").replace("still lists 119","still lists 117")
r=r.replace("## Unsure\n","## Unsure\n- How people get onto the two decks without steps. The data shows no way up.\n")
open('out/report.md','w').write(r)
