import json
p='out/review-delta.json'; d=json.load(open(p,encoding='utf-8'))
d['summary']="The river, tunnels, exits and names are right and unchanged. Bays of ground nobody can reach beside the landings are still drawn as plain floor, open to the landing, so the map does not have what the regeneration ticket asks for. Four of them are for the cartographer; the one at J-9 needs an editor, as the game map colours it as land."
d['remarks']={}
d['new']=[
{"role":"cartographer","cell":"H-9/b3","box":[906,912,1042,1206],"ids":["floor-1","floor-3","floor-4","wall-20","wall-21","wall-23"],"severity":"medium","category":"wrong",
"title":"Four closed bays beside the landings read as floor people can walk to",
"text":"Four bays run on from the landings as plain floor, with no line at their neck and with walls at full strength, so a player would think they can walk in. reachable.geojson has all four out of reach, and the game map leaves them without its floor colour while it colours the landings beside them. Both conditions of F-03 hold, so each is a part nobody can reach. They lie at the landings' own height, so they are not raised ground (F-05): the floor stays.\n"
"The bays, and about where people stop: (1) H-7, x 944 to 1008, y 914 to 950; unseen walls at (935,950) and (943,958) to (943,963). (2) H-8, x 944 to 976, y 976 to 1013; unseen wall (946,970) to (959,977), stops both ways. (3) G-9, x 906 to 949, y 1126 to 1168; unseen wall (912,1120) to (908,1123), stops both ways. (4) H-9, x 972 to 1040, y 1136 to 1208; no unseen wall crosses this neck, but the reached floor ends at about x 1002 on steep ground, with a drop at (1010,1215) to (1016,1208).\n"
"Right: a natural wall line at full strength across each neck, from the rock to the shore, about (936,946) to (944,958); (946,984) to (956,976); (906,1138) to (913,1126); (1000,1201) to (1009,1209). Check each against the heights. Behind it the bay keeps its floor, and its own lines get data-unreached=\"1\". For that, split wall-20, wall-21 and wall-23 at the necks; their parts round the landings keep full strength. Also in: G-7, G-8, H-7, H-8, G-9."},
{"role":"data","cell":"J-9/c4","box":[1250,1166,1304,1246],"ids":["floor-5","wall-26"],"severity":"medium","category":"wrong",
"title":"For the editors: is the bay north of the South Landing's pier closed?",
"text":"The regeneration ticket names this bay, (1282,1209), as closed ground drawn as floor. It is still plain floor, open to the landing at about (1260,1238). The two sources disagree. The data has it out of reach: the reached floor ends at about x 1256, among rocks with steps of about 2 yalms at (1253,1237) to (1264,1244), and no unseen wall crosses the neck. The game map gives the bay the same floor colour as the landing, unlike the four bays by the western landings. F-03 leaves such a case to an editor. If it is closed: a wall line at full strength across the neck, about (1249,1234) to (1264,1246), and data-unreached=\"1\" on the bay's own lines behind it, with the floor kept. If people can get in, it stays as it is. Also in: J-10."}]
d['changes']=[{"id":"F007","status":"open","why":"The drawing has not changed: at (1135,1184) wall-26 still turns back in the narrow hook, and the finished map shows the eyelet at zoom 8."}]
json.dump(d,open(p,'w',encoding='utf-8'),indent=1,ensure_ascii=False)
open('out/report.md','w',encoding='utf-8').write("""# Review r0 of map 2/1, for regeneration ticket #325

All 40 cells looked at. No role has run, so the drawing is that of the last run, and the bays the ticket names are still plain floor. Two new findings, both medium: four closed bays for the cartographer, and the bay at J-9 for the editors. F007 (tiny loop at I-9) stays open.

## Routes

- Jugner Forest (F-10) to the southern Newtpool landing: F-10, F-9, G-9, G-10. Clear. From the landing the floor seems to lead on north to H-9: raised.
- Jugner Forest (F-10) to the west landing of Newtpool: F-10, F-9, G-9, G-8. Clear. At its south end the floor seems to lead on into G-9/c3: raised.
- Jugner Forest (F-10) to the Central Landing and its pier: F-10, F-9, F-8, G-8, G-7, G-6, H-6. Clear. Side bays at H-7 and H-8 look open: raised.
- Jugner Forest (I-12) to the South Landing and its pier: I-12, I-11, I-10, J-10. Clear. The bay at J-9 looks open: raised for the editors.
- River from 2/2 (G-4) to L-12 and to its south end (H-11): both arms join, all three ends fade out. Clear.
- Dead ends of the tunnels, F-8, F-9 and I-11: drawn closed, no exit is in the data (tunnel-ends). Cleared up.

## Unsure of

- **The bay at J-9.** The data has it out of reach, the game map colours it as land. F-03 leaves that to an editor, although the ticket already names it.
- **How the closed bays should look.** The ticket says they are "drawn as floor". F-03 keeps the floor of such a part and makes its lines paler, so the finding asks for a closing line and pale lines. The islands beside them are bare paper with full lines. If the editors want the bays bare as well, a remark should say so.
- **The neck at H-9** has no unseen wall across it. That it is closed rests on the simulated walker, the steep ground and the game map's missing colour. Nobody has tried it in the game, as far as the files here say.
- **The closing lines' places** are read from the reached floor and the stops, good to some px.
- **Left out:** the smaller pieces out of reach along the shores, at the piers and round the knolls, under about 350 yalm². They are edges of the landings, no bays.
- **Newtpool's leader** passes over the closed bay at H-8 and ends in open water. It can stay when the bay's lines get paler.

## Large ground out of reach

- Islands and far banks (I-6, I-8, J-8, K-10, L-10, H-7 east of the bay, H-10 east bank): bare paper, as on the game map and for river-course and east-bank-strips. Not raised.
- The bays at H-7, H-8, G-9, H-9 and J-9: raised.

## Tool warnings

- lint: six of the seven loose ends are the river's open ends; the seventh is ledge-1, which ends where the slope can be walked.
- reach: the nine places are meant (two-landings, bank-north-ways); the reasons hold.
- doors: _02s and _02t belong to the barges at the piers.
- drops: judged from the list and the pictures, not each one on the height map. The tallest are at the barges and piers. Those at (1253..1264, 1237..1244) are the rocks in the neck of the bay at J-9.
- leaders: Newtpool ends on the water it names. labels and decor-check are clean.
""")
