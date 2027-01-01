import json
p='out/handoff.json';h=json.load(open(p))
i=[k for k,e in enumerate(h) if e['id']=='outer-heights-left-out'];assert len(i)==1
h[i[0]:i[0]+1]=[
{"id":"far-cliffs-pale","for":["decorator","reviewer"],"applies_to":{"box":[655,457,1376,1446]},"text":"As the remark ticket-2026-12-31 asks, the far cliffs of the high land round the field are drawn, each with data-unreached=\"1\" (group far-cliffs, wall-20 to wall-31): E-9 to F-11, F-6 to J-6 and on up the west side of the Fei'Yin field to I-4, and I-10 to K-10. Nobody gets to them and the land between them has no floor: no arrow or height tone belongs there. Their shape is that of the full texture map. Free ends are where the terrain of the data ends, or where the cliff runs out (1375,1303). Where a cliff shows two edges side by side, mostly one line stands for both. The short line at K-10 is not on the game map, but the texture map shows a cliff there. Labels may have to keep clear of these lines, such as Pso'Xja at I-5 and H-6."},
{"id":"far-cliffs-not-named","for":["decorator","reviewer","editor"],"applies_to":{"box":[672,640,1420,1420]},"text":"The game map also shows far cliffs that the remark ticket-2026-12-31 does not name, and they are still left out: south of the way to Xarcabard and west of the north-west tower (F-6 to G-7, E-7 to F-9), south of G-10 to H-11, and between the Fei'Yin field and the coast (K-5 to K-7). The full texture map shows their shape, so they can be drawn the same way. Question for the editor: should they be drawn too?"}]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
p='out/report.md';r=open(p).read()
a=r.index('## This round');b=r.index('The rest of this report')
r=r[:a]+"""## This round

- ticket-2026-12-31, done: it holds. W-06 wants far cliffs pale, E-11 wants them alike on both eras, and the game map draws these. The full texture map shows their true shape, which the last runs said was missing. Twelve pale lines are new (wall-20 to wall-31, group far-cliffs), each with data-unreached="1": E-9 to F-11, F-6 to J-6, and I-10 to K-10. The northern cliffs are followed to their end, up the west side of the Fei'Yin field to I-4, so that they are not cut off at a cell's edge. No floor was added and no other line changed.
- I could not see 136/0 from here. Whether the lines match it one by one is for somebody who has both maps.
- dry-hollows-pits and tower-rings-out still hold: the three pits are marked and brown in the preview, and no plan of a tower is drawn.
- The brief's table "Hollows with water" lists the same three hollows as deep water and says each is a pond. The remark dry-hollows-pits (Spalose, 2026-12-29) says pits, and W-12 of the style guide names these three as pits, so they stay pits. The table is newer, so an editor may want to look.
- The name of the way into Dynamis is the decorator's; I changed nothing for it.
- Checks: all 10 exits are reached. Of the 26 loose ends, 12 are new, where the far cliffs end. The check for drops names 145 places, as in the last run; I did not go through them one by one.

"""+r[b:]
o="- The game map's outlines of high ground outside the floor are left out.\n";assert o in r
r=r.replace(o,"- Far cliffs that the remark does not name are left out: F-6 to G-7, E-7 to F-9, G-10 to H-11 and K-5 to K-7. A second, inner cliff edge at I-10 to J-11 is left out too, as on the game map.\n- South of y 1344 the game map takes the south-eastern cliff on to K-11. The data has no terrain there, so the line ends at y 1344.\n")
a=r.index('- Whether the editors want those outlines');b=r.index('- The coast north of y 864')
r=r[:a]+"""- Whether the far cliffs not named in the remark should be drawn as well. The game map has them, and the west and the east look emptier without them.
- The short pale line at K-10 stands alone. The texture map shows a cliff there, but the game map does not draw it.
"""+r[b:]
r=r.replace('- The coast north and south of the floor.\n','- The coast north and south of the floor.\n- The far cliffs named in the remark, as pale lines.\n')
open(p,'w').write(r)
