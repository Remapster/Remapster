import json
ch=[("F001","The label reads \"Aht Urhgan\" over \"Whitegate\", spelled and broken as on 71/2, where the game map of 71/1 prints it. The arrow points west from the end of the drawn way."),
("F002","No wall crosses at x 856. The way runs on to x 816 with dashed sides and fades out, as at the exit of 71/2."),
("F003","The gallery is laid floor all the way round, its edges are unbroken over both corridors, and the corridor sides are dashed under it, as on 71/2."),
("F004","The six wall outlines are gone and the arena's wall runs on behind the stands."),
("F005","The six stands have the paper fill, the thin brown outline and the open side of those on 71/2, and are 16 px deep where those are 15 to 17."),
("F006","All eight gates have a pier on each side, dashed under the gallery, and leave about 15 px open.")]
new=[dict(map="71/1",role="cartographer",cell="I-8/a3",box=[1101,1011,1120,1037],ids=["wall-t7e3e3.2","wall-t7e3e3.3"],severity="low",category="correctness",
title="The gate in the east corridor has lost its piers; the gates on 71/2 now have them",
text="The gate _jz4 at (1114, 1024) is 4.5 yalm wide, about 14 px (doors.md). Its two piers (wall-3, wall-4) were left out when the gallery was laid over the corridor, so the corridor now runs through 22 px wide. In the same round the eight gates on 71/2, of the same size but barred, were given piers under the gallery (wall-19 to wall-34 there). Right, as on 71/2 (R-06, Z-01): on walls-hidden, a small corner on each side at x 1114 that leaves about 15 px open. There each corner is one line, such as M895,804 L892,804 L892,800: a 3 px pier that also carries the first 4 px of the corridor's side towards the outer edge, and the side line goes on 4 px past the pier, so that the dashes make no dark spot. The west corridor is not part of this finding: the data lists no door there, and the entrance of 71/2 has no piers either.")]
json.dump({"format":"remapster-review-delta/1","summary":"The two maps now look as if one hand drew them: the same exit, gallery and stands, drawn alike. All six findings are fixed. One small difference is new: the gate in the east corridor of 71/1 lost its piers while those on 71/2 got theirs.","new":new,"changes":[dict(id=i,status="fixed",why=w) for i,w in ch]},open("out/review-delta.json","w"),indent=1)
open("out/report.md","w").write("""# Zone review r1, zone 71 (The Colosseum)

All six findings of r0 are fixed. The exit, the gallery and the stands are now drawn alike on 71/1 and 71/2. One new finding, low: the gate in the east corridor of 71/1 lost its piers, while the gates on 71/2, of the same size, got theirs.

## What I am unsure of

- **The link of the exit.** On 71/1 the label `exit.whitegate` has `link` 50; on 71/2 it has none, as the data gives no zone number. The decorator of 71/1 wrote that the number is from its own knowledge. Nothing in my files confirms it, and nothing of it shows on the map, so I raised nothing. Someone should check it and set both maps alike.
- **Whether anyone can reach the gallery of 71/1.** I saw no stairs to it. If it is out of reach, F-03 would lighten its lines.
- **The east corridor of 71/1.** The game map leaves its end open but names nothing there; the map closes it where the floor ends.
- **Lines across the ways under the gallery.** On both maps the gallery's edge runs solid across the corridors where people walk through below, as on the game maps. I take that as right by F-07, but a player may read it as a closed wall, most of all at the entrance of 71/2 (`wall-t6a874`).
""")
