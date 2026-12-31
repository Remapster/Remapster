import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage']['G-6']="way to Mamook goes over into its tunnel, bushes and coast clean; the brief marks this exit for one direction, and its red arrow is missing: raised"
d['summary']="The changes of this run are all on the map: bushes in place of the trees, the new ledge on Tandjana Islet with its red arrow, and paler coasts on the two bare islets. The ways, exits and names read well. The islet's exit to Mamook works one way by the data and has no red arrow, and one bush runs into a mountain."
d['remarks']={
"cartographer:bare-islets-paler":"followed: wall-1 and wall-3 have data-unreached and show paler, shapes kept; the coasts of Tandjana Islet and the mainland are at full strength",
"cartographer:drop-f6":"followed: ledge-38 has exactly the points given, from wall-7 to wall-10, with no gap",
"decorator:bushes-not-trees":"followed: all 30 thickets have data-tree=bush and show bushes, no tree is left, the four mountains stayed",
"decorator:drop-arrow-f6":"followed: drop-islet-west crosses ledge-38 at (728,734), points west, size 0.5; drop-islet stayed"}
d['new']=[
{"role":"decorator","cell":"G-6/b3","box":[880,774,918,804],"ids":[],"severity":"medium","category":"missing",
"title":"The islet's one-way exit to Mamook has no red arrow",
"text":"The brief's table of exits marks z1ga (Mamook, at (912,802)) as one way: people only leave here. The map shows it like the two-way exits, so a player would count on coming back this way. E-09 asks for the red arrow at the mouth of an exit that the data marks for one direction only. Right: a small rm-one-way at the tunnel's mouth, about (893,784), pointing east into the tunnel, the way people go; size about 0.3 to 0.4, as the way is only 6 px wide there. The brown arrow and the name Mamook stay, as people do leave here. The hand-set marker at (894,787) is called zone_from_1, which could also be read as the place where people arrive from Mamook. If you find proof that people only arrive here, say so in your reply: then the arrow points west and the brown one goes."},
{"role":"decorator","cell":"I-8/c3","box":[1126,1010,1194,1056],"ids":["thicket-m-5","mountain-1"],"severity":"low","category":"readability",
"title":"A bush runs into the northern mountain",
"text":"The one large bush of thicket-m-5 stands at about (1126,1011) to (1194,1055), east of its outline, and its right part lies behind mountain-1. The mountain has no fill between its strokes, so the leaves show through its west flank and peak and the two tangle. On the game map the clump stands beside the mountain, clear of it. Right: the bush clear of the mountain, for example with the outline of thicket-m-5 a little farther west or smaller, still clear of the arrow to Jade Sepulcher. The mountain stays where it is."}]
d['changes']=[{"id":"F001","status":"fixed","why":"wall-1 and wall-3 now show at about half strength all the way round, with the same shapes; the other coasts are as dark as before."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review of 52/2, Bhaflau Thickets, regeneration run, r0

The four new remarks are followed, and F001 (coasts of the two bare islets) is fixed. The ticket's bushes are on the map; its signal tower is on 51 and 52/1, not here. Two new findings for the decorator: the missing red arrow at the islet's one-way exit to Mamook (medium), and a bush that runs into the northern mountain (low).

## Routes

- Alzadaal Undersea Ruins to Mamook, on the islet: G-5, F-6, G-6. Open all the way; raised the missing red arrow at the Mamook end.
- Alzadaal Undersea Ruins or Mamook to Halvung: F-6, F-5. Two ledges with red arrows, both down to the west; it is clear that there is no way back.
- Halvung to the rest of the islet: F-5, F-6. Ends at ledge-38; the arrow says why.
- Jade Sepulcher to Mamook, on the mainland: I-8, H-9, I-9. Open, both tunnels and arrows clear.
- Jade Sepulcher to the camp and Mamool Ja Training Grounds: H-9, H-10, H-11. The narrow way is open past door _1g1; the dashed way fades beside the name, with no arrow, as N-01 asks.
- Islet to mainland: no way on this map, and the picture shows none.

## Unsure

- **Direction of the islet's exit to Mamook**, z1ga: the brief says people only leave here. The hand-set marker there is called zone_from_1, which may mean the opposite. Somebody should try it in the game.
- **Red arrow at ledge-t1ce37**: it rests on the heights (about 2 yalms) and on the simulated walker, not on a try in the game. The one at ledge-38 was tried.
- **South edge of the mainland valley**, (1064, 1212) to (1114, 1230): the data has no barrier there; the wall follows the game map.
- **Aht Urhgan Whitegate** is in the brief's exits at (813, 1396), set by hand. The spot is in the sea, on no floor, so I did not ask for a name.
- **Bushes against 52/1**: I see only this map, so I could not compare the two side by side.
""")
