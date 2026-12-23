import json
c=lambda i,s,w:dict(id=i,status=s,why=w)
d={"format":"remapster-review-delta/1",
"summary":"Maps 1 and 2 now fit together: the great hall has one tone across the seam, the two pits are brown on both, and all six openings of map 2 show the way on. Nothing worse than low is left: the pits, pools and clams of maps 3, 4 and 5 still differ from the others, and the south pit at the seam meets the wall on map 1 but not on map 2.",
"new":[dict(map="173/2",agent="cartographer",cell="N-8",box=[1712,998,1748,1020],ids=["wall-t3089e","wall-t62aa1"],severity="low",category="correctness",title="A gap shows between the south pit and the wall, where nobody can pass",
text="Here a strip of floor about 8 px wide runs between the pit's south edge at (1730, 1005) and the hall's wall at (1730, 1014), as if one could walk round the pit. The walkable floor breaks off there, at about x 1728 to 1741: the pit's rim goes straight up into the cave wall. Map 173/1 now draws the same pit, at its (196, 1238), joined to the wall, and the game's map has it so too. Let the pit's south side meet the wall here, so the only way past is between the two pits.")],
"changes":[
c("F001","fixed","Both holes are brown pits with no ripples and match the pair on map 173/1."),
c("F002","fixed","All six openings now have a short way on with thin sides that fades out, as on the maps they lead to."),
c("F003","fixed","The hall has the plain floor colour on this map and on 173/2, so the seam at (256, 1217) shows no change; the patches on the bridges and the tone edge are gone."),
c("F004","fixed","The hall's walls run on under both bridges as dashes, as on 173/2 and 173/5."),
c("F005","fixed","The way on goes straight north from the wall ends and the arrow goes on from it."),
c("F006","fixed","Both lines are flush left, as Western Altepa Desert on 173/5."),
c("F007","open","The map has not changed: the four pits are still dark brown, while 173/1 and now 173/2 have the lighter brown."),
c("F008","open","The map has not changed: the two pits are still pale tan, while 173/1 and now 173/2 have the brown."),
c("F009","open","The map has not changed: the fifteen small pools are still green."),
c("F010","open","The map has not changed: there are still no thin sides at (1185, 1472). The other side, on 173/2 at (960, 960), has them now."),
c("F011","fixed","The clam is a ribbed shell of about the size of the one on 173/2. It has a light fill and the other has none, which does not matter at this size."),
c("F012","open","The map has not changed: the clam is still a bare ring, while 173/1 and 173/2 have a ribbed shell."),
c("F013","open","The map has not changed: the clam is still a filled dot, while 173/1 and 173/2 have a ribbed shell."),
c("F014","fixed","The five boulders are gone. The two rocks now at (558, 1150) and (531, 1114) stand for tall outcrops one walks round, which is another thing and fine."),
]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/notes.md','w').write("""# Zone 173, review 2: what I am unsure of

- **South pit at the seam of maps 1 and 2.** Map 1 joins it to the wall, map 2 leaves a gap. The walkable floor has a break of only about 4 yalm there, so I went by that and by the game's map. I did not try it in the game.
- **Pit colour.** Maps 1 and 2 now share map 1's brown. That it is this brown, and not map 3's or map 4's, is taste.
- **Way on, map 5 to map 2.** I still do not know why its thin sides are missing; it is with `compose`.
- **What is left on maps 3, 4 and 5** is only low, so nothing sends these maps back. If people want the pits, pools and clams to match, those maps need a round of their own.
""")
