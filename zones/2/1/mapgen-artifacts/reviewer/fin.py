import json
p='out/review-delta.json'; d=json.load(open(p,encoding='utf-8'))
d['summary']="The bay north of the South Landing is now closed: a wall at full strength crosses its neck, and the bay keeps its floor behind pale lines, like the four bays by the western landings. With that the map has all three spots the regeneration ticket names. The rest is right, and nothing new was found."
d['remarks']={"cartographer:south-landing-bay":"followed"}
d['new']=[]
d['changes']=[{"id":"F009","status":"fixed","why":"Settled by the remark south-landing-bay: wall-26 crosses the neck at full strength from (1249,1234) to (1265,1246), wall-52 round the bay is pale, and the floor stays. The lines join without gaps; the landing and its pier are open to each other as before."}]
json.dump(d,open(p,'w',encoding='utf-8'),indent=1,ensure_ascii=False)
open('out/report.md','w',encoding='utf-8').write("""# Review r0 of map 2/1, after the remark south-landing-bay

All 40 cells looked at. The bay at J-9 is closed as the remark asks, so F009 is fixed. The map has all three spots of the regeneration ticket: (1025,1176), (1282,1209) and (977,933). Nothing new was found.

## Routes

- Jugner Forest (F-10) to the southern Newtpool landing: F-10, F-9, G-9, G-10, H-10. Clear. The way north to H-9 ends at a wall; the red arrow on ledge-1 points down to the east, and the way round the ledge's west end is open.
- Jugner Forest (F-10) to the west landing of Newtpool: F-10, F-9, G-9, G-8. Clear. The landing ends at a wall at G-9/c2.
- Jugner Forest (F-10) to the Central Landing and its pier: F-10, F-9, F-8, G-8, G-7, G-6, H-6. Clear. The bays at H-7 and H-8 are closed off.
- Jugner Forest (I-12) to the South Landing and its pier: I-12, I-11, I-10, J-10. Clear. The bay at J-9 is closed off at (1249,1234) to (1265,1246), on the rocks the height map shows there.
- River from 2/2 (G-4) to L-12 and to its south end (H-11): both arms join at K-11, all three ends fade out. Clear.
- Dead ends of the tunnels, F-8, F-9 and I-11: drawn closed, no exit is in the data (tunnel-ends).

## Unsure of

- **How the closed bays look.** They keep their floor with pale lines, as F-03 and the remark south-landing-bay have it. The ticket complains of bays "drawn as floor"; the remark is the later word, so this is not raised.
- **The neck at H-9** has no unseen wall across it. That it is closed rests on the simulated walker, the steep ground and the game map's missing colour. The files here tell of no try in the game at this one.
- **Newtpool's leader** crosses the landing's edge twice and the shore once, more than N-11 allows. The landing lies between the name and the pool (water-names-moved). Not raised.
- **The red arrow on ledge-1:** people can walk back up round the west end. The edge itself only goes down, so the arrow is right by E-09.

## Large ground out of reach

- Islands and far banks: bare paper, as on the game map and for river-course and east-bank-strips.
- The bays at H-7, H-8, G-9, H-9 and J-9: closed at the neck, pale lines, floor kept.

## Tool warnings

- lint: seven loose ends, six at the river's open ends and one at ledge-1, which ends where the slope can be walked.
- reach: nothing but places meant by a handoff; the reasons hold.
- doors: _02s and _02t belong to the barges at the piers.
- drops: judged from the list and the pictures, not each one on the height map. The tallest are at the piers and barges.
- leaders: Newtpool, see above. labels and decor-check are clean.
""")
