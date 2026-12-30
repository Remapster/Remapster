import json
p='out/review-delta.json'; d=json.load(open(p,encoding='utf-8'))
d['summary']="The four closed bays by the western landings now have a wall across their necks and pale lines, so the ways end where people stop. The loop at I-9 is gone, and nothing new was found. Of the regeneration ticket only the bay at J-9 is left as it was: the data and the game map disagree there, and an editor has to decide."
d['remarks']={}; d['new']=[]
d['changes']=[
{"id":"F007","status":"fixed","why":"wall-8 and wall-26 meet in one plain corner at (1138,1193); at zoom 6 no eyelet shows, and floor and water follow the lines."},
{"id":"F008","status":"fixed","why":"A wall at full strength crosses each of the four necks, where the reached floor ends to within a few px. The bays keep their floor, and wall-48 to wall-51 round them are pale (F-03). All lines join without gaps, and the landings and tunnel mouths are still open."},
{"id":"F009","status":"open","why":"The bay is drawn as before, open to the landing. No editor has answered yet; the cartographer's handoff bay-j9 asks the same question."}]
json.dump(d,open(p,'w',encoding='utf-8'),indent=1,ensure_ascii=False)
open('out/report.md','w',encoding='utf-8').write("""# Review r1 of map 2/1, for regeneration ticket #325

The 29 cells of this review looked at. F007 and F008 are fixed, nothing new was found. F009, the bay at J-9, stays open for the editors, so the map has two of the ticket's three spots on it: (1025,1176) and (977,933) are closed, (1282,1209) is not.

## Routes

- Jugner Forest (F-10) to the southern Newtpool landing: F-10, F-9, G-9, G-10, H-10. Walked again. The way north to H-9 now ends at a wall. The new red arrow on ledge-1 points down to the lower east side; the way round the ledge's west end is open.
- Jugner Forest (F-10) to the west landing of Newtpool: F-10, F-9, G-9, G-8. Walked again. The landing now ends at a wall at G-9/c2.
- Jugner Forest (F-10) to the Central Landing and its pier: F-10, F-9, F-8, G-8, G-7, G-6, H-6. Walked again. The bays at H-7 and H-8 are closed off.
- Jugner Forest (I-12) to the South Landing and its pier: I-12, I-11, I-10, J-10. Clear. The bay at J-9 still looks open: F009.
- River from 2/2 (G-4) to L-12 and to its south end (H-11): from r0, clear.
- Dead ends of the tunnels, F-8, F-9 and I-11: from r0, drawn closed, no exit is in the data.

## Unsure of

- **The bay at J-9 (F009).** The data has it out of reach, the game map colours it as land. F-03 leaves that to an editor.
- **How the closed bays look.** They keep their floor with pale lines, as F-03 has it. The ticket complains of bays "drawn as floor"; if the editors want bare paper there, a remark should say so.
- **The neck at H-9** has no unseen wall across it. That it is closed rests on the simulated walker, the steep ground and the game map's missing colour.
- **Newtpool's leader** crosses the landing's edge twice and the shore once, more than N-11 allows. The landing lies between the name and the pool, and the old course would now cross the wall in the neck at H-8 and the bay's line. Not raised.
- **The red arrow on ledge-1:** people can walk back up round the west end. The edge itself, some 4 to 5 yalms high, only goes down, so the arrow is right by E-09.

## Tool warnings

- lint: the same seven loose ends as in r0, the river's open ends and ledge-1.
- reach: the four new islands are the closed bays, meant (bay-h7, bay-h8, bay-g9, bay-h9). The other nine are as in r0.
- doors: _02s and _02t belong to the barges at the piers.
- drops: fewer than in r0, the tallest unchanged; not gone through again one by one.
- leaders: Newtpool, see above. labels and decor-check are clean.
""")
