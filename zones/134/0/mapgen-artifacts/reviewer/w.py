import json
d={"format":"remapster-review-delta/1",
"summary":"The ten gone exits are closed and nothing is drawn behind them; walls, ledges and towers are as on the original. One name came over from the original that is wrong here: the way out to Beaucedine Glacier is called Dynamis - Beaucedine, the name of this map itself. The three hollows are brown as on the original, though the brief lists water in them; that is a question for the editors.",
"remarks":{},
"coverage":{
"S1":"The gate to Fei'Yin is one straight solid wall from side to side; the hall behind it is gone. The pale snow behind is meant (feiyin-behind). The fallen grating lies behind the wall, rightly left out.",
"S2":"The way to Xarcabard ends at wall-26, where the walkable floor ends; nothing behind it. The northwest tower stands clear, no number, no arrow.",
"S3":"The middle tower stands on open ground, clear of the ledges; no number. The hollow beside it is brown: see the finding on the hollows.",
"S4":"The north tower stands clear of ledge and wall; no number, no arrow.",
"S5":"The east tower stands on open ground, clear of the ledge; no number.",
"S6":"The sea's name is in the same place as on the original, on coloured water. The 0.3 px to wall-6 is its text box; the letters are well clear of the coast.",
"S7":"The way to Ranguemont Pass ends at wall-20, where the walkable floor ends; the tunnel behind is gone. The pale far cliffs are the original's.",
"S8":"The southwest tower stands close to wall-t502a7 but does not touch it, as on the original; no number.",
"S9":"The south tower stands clear of the walls; no number, no arrow.",
"S10":"The way to Batallia Downs ends at wall-23, where the walkable floor ends; the tunnel behind is gone.",
"whole":"Ways, walls, ledges and coast are as on the original, and the reachable floor covers the same ground but for the closed ways. Two things: door.dynamis names this map itself in F-12, and the three hollows (J-7, H-9, G-10) are brown though the brief has water in them."},
"new":[
{"role":"decorator","cell":"F-12","box":[687,1357,915,1502],"ids":["door.dynamis"],"severity":"medium","category":"wrong",
"title":"The way out to Beaucedine Glacier has the name of this map itself",
"text":"door.dynamis reads \"Dynamis - Beaucedine\" with a leader to the way at (801, 1361) in F-11. That is right on the original, 111/0, where people go into Dynamis there. This map is Dynamis - Beaucedine, so here the name leads a player to the place where they already are. The brief's table of exits has, for this map, \"Beaucedine Glacier (111)\" at (800, 1356), and N-02 asks for the name of the zone the way leads to. Right: the text \"Beaucedine Glacier\", with the same type (door), place, leader and dot. Put the label's note right too: it cites the exit into Dynamis."},
{"role":"data","cell":"H-9","box":[1031,1091,1050,1114],"ids":["wall-tc261f","wall-t15ed2","wall-t515f1"],"severity":"medium","category":"wrong",
"title":"For the editors: three hollows are brown pits, but the data has water in them",
"text":"The brief lists deep water at the bottom of three hollows: H-9 (1042, 1103), J-7 (1234, 847) and G-10 (946, 1327). W-12 (Akaden, 2026-12-31) makes such a hollow a pond, and the game map tints them green. Here they are brown pits (data-pit), and so they are on the original, 111/0, after W-12's words of 2026-12-29 that call these same three dry. As the original is approved and both maps should look alike, I do not send this map back for it. The editors decide which words count. If ponds: change 111/0 and this map together; the cartographer takes data-pit off the three outlines and keeps the floor out, the decorator fills them with rm-f-pond. Also in: J-7, G-10."}],
"changes":[]}
json.dump(d,open("out/review-delta.json","w"),indent=1,ensure_ascii=False)
open("out/report.md","w").write("""# Review r0, 134/0 Dynamis - Beaucedine

Two new findings, none open from before.

- Medium, decorator: the name "Dynamis - Beaucedine" (F-12) came over from the original. On this map it names the map itself. The way leads to Beaucedine Glacier by the brief's table of exits.
- Medium, for the editors (`data`, does not send the map back): the three hollows in H-9, J-7 and G-10 are brown pits, as on the original, but the brief has deep water in them.

The three ways through rock and the Fei'Yin gate end at a solid wall that meets both sides, where the walkable floor ends. The six towers have no number, name or arrow.

## Routes

- Rocks in the southwest (E-11) to the southwest tower (G-9), by F-11, F-10, F-9: clear, closed at the rocks. The leader in F-11 points to the way out, but with the wrong name: raised.
- Fallen trunk in the south (H-11) to the south tower (H-10), by I-11, I-10: clear, closed at the trunk.
- Rockfall in the northwest (F-6) to the high terrace, by G-6, G-7, H-7: clear, closed at the rockfall.
- Northwest tower (F-7) to the high terrace (G-8), by F-8: clear.
- Fei'Yin gate (J-5) to the low ground (J-8), by the ramp in J-6, then J-7, I-7: clear. The gate reads as shut. The hollow in J-7 reads as a dry pit: raised.
- The six towers: each reads as a tower on open ground, with room to walk round it.

## Unsure of

- The hollows. W-12 has two dated texts that disagree on these three: dry (2026-12-29) and water by the floor data (2026-12-31). The original still has them brown. The editors should decide for both maps at once.
- The name at the way out. I go by the brief's table, whose place is marked "set by hand, not exact". If the editors want no name there on Dynamis maps, the label and its leader go.
- The pale snow behind the Fei'Yin gate, (1170, 499) to (1322, 586). By the handoffs nobody could get there on the original either, so I left it (F-03).
- Drops. The tool lists 144 without a line that the original has too, and one of 1.5 yalm at (704, 1358): a small rock in the narrow way. I did not check the 144 one by one, nor the terrace drops of stops.geojson.
""")
