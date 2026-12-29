import json
C=[("F001","ledge-1, ledge-3, ledge-5 and ledge-7 are each one closed line from wall to wall, as on the other maps."),
("F002","Each of the four drops has one red arrow from the high to the low side: west at x 871, north at y 1063, east at x 983, west at x 1193. The last one fits the passage from map 2."),
("F003","All three ice pillars are drawn with paper inside and the outline of a landmark, in the size of those on maps 3, 9 and 10. The lobed shape in the south-east cave is close to frozen-waterfall on map 10. The arrow one-way-1 keeps clear of the hall pillar."),
("F004","A small arrow crosses ledge-t6baec from the hall to the south. Its point touches the rim of the upper room, but the strip has no more room, and the way down is clear."),
("F005","The sides of both ways are solid and fade out, as on maps 5 and 9 on the other side."),
("F006","Both pillars are landmarks now, 21 and 22 px wide, and match those of maps 3, 9 and 10.")]
json.dump({"format":"remapster-review-delta/1","summary":"All six findings are fixed on the maps. The drops, red arrows, ice pillars and passages are now drawn alike on all ten maps, and the 26 passages still fit from both sides. Nothing new.","new":[],"changes":[{"id":i,"status":"fixed","why":w} for i,w in C]},open("out/review-delta.json","w"),indent=1)
open("out/report.md","w").write("""# Zone review r1, zone 69

Looked at: maps 1, 6, 7 and 8 whole, and all 26 passages from both sides again. All six findings are fixed; there are no new ones.

## Unsure

- Whether people can walk up the steps that now have a closed line and a red arrow. No one has proof from the game. It rests on the heights (3 to 4 yalms) and the look of the rock, and it is now the same on maps 1, 3, 4, 6, 7, 8 and 10. If it is wrong, it is wrong on all of them.
- Map 8, the arrow at the south end of the east hall: its point touches the rim of the upper room, as the low strip is only 19 px deep.
- Map 5 still draws its ice pillar at (1019, 1057) as a wall outline. It looks nearly like the landmark on the other maps, so it is no finding.
""")
