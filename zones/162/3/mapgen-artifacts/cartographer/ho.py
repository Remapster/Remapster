import json
D=["decorator","reviewer"];R=["reviewer"]
def e(i,f,t,b,**k): return dict(id=i,**{"for":f},text=t,applies_to={"box":b},**k)
h=[
e("quarters-ne",D,"The raised north-east quarter and the hall behind it are an island on purpose: a drop of 4 yalms to the aisle at 48. People can only drop down here; the teleporter markers stand on the quarters, so that is most likely the way up (not verified).",[1003,853,1131,1045],meant=True),
e("quarters-sw",D,"As quarters-ne: the south-west quarter with its hall is an island on purpose.",[853,1067,981,1259],meant=True),
e("quarters-se",D,"As quarters-ne: the south-east quarter with its hall is an island on purpose.",[1003,1067,1195,1195],meant=True),
e("cross-drop",["decorator"],"The four L-shaped ledges round the cross are drops of about 4 yalms, from the quarters (52) down to the aisles (48), one way. E-09 is for you to judge; the game map has no arrow here.",[918,982,1066,1130]),
e("west-stairs",["decorator"],"Three flights, drawn as plain floor. Measured in steps of about 0.3 yalm: x 870 to 894 at y 986-998 (52 at the east end up to 56), y 934 to 985 at x 858-870 (56 at the south end up to 64), x 832 to 858 at y 922-934 (64 at the east end up to 68, where the map's data ends). Flat landings at the two corners. The game map marks the ends of the flights with lines across.",[832,922,894,998]),
e("closed-stubs",R,"Nine short strips of floor in the data, sticking out of the three small halls, are left out and the wall is closed there. I looked at all nine from inside: the wall runs unbroken. The game map has none. Their traced side lines are left out too.",[832,832,1216,1280]),
e("pillars-stones",D,"Pillars, rock heaps and the five teleporter stones (1 to 1.6 yalms high) have no line; the drops the check lists are these. The game map draws none.",[918,854,1194,1258]),
e("straight-walls",R,"The ground is dark veined stone that could pass for rock. The walls and floor are drawn as built because their edges are dead straight in the data and on the game map.",[832,854,1194,1258]),
e("east-corridor-tone",R,"In the preview the east corridor turns lighter than the aisle it leaves, though both lie at 48. The drawing has no edge there; the tone comes from compose.",[1066,1050,1120,1062]),
]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report: 162/3, Castle Zvahl Keep, r0

No remarks and no findings were open.

## Drawn
- The main hall with its cross of sunken aisles, three small halls with their corridors, the east corridor to map 2 and the west stairs to map 4. Walls are straight, on the floor edge of the data; they fit the game map to a few px.
- Corridors have their true width (12 px, 7.5 yalms), narrower than on the game map.
- Four ledges round the cross: measured at five places, the drop is about 3.4 yalms at the edge, 4 in all. Straightened from a slightly scalloped edge.
- Both passages are open. The floor past them runs on 32 px and fades.

## Left out on purpose
- Nine closed strips of floor at the small halls. All nine were looked at in 3D: the wall is unbroken.
- Pillars, rock heaps and teleporter stones.
- All traced lines: 18 are sides of the strips, 3 are rock heaps, 12 are bits of the ledges, which are drawn whole instead.

## Checks
- lint and doors: nothing. Both passages are drawn.
- reach: three islands, meant (see the handoff).
- drops: 19 without a line, 1.6 yalms at most. The 16 the check printed are teleporter stones and a rock heap; it did not print the last three, which are lower.

## Unsure
- Built or natural: the texture is dark veined stone. Drawn as built because everything is straight.
- The way up from the aisles to the quarters: I assume the teleporters, and did not verify it.
- The east corridor is lighter than the aisle in the preview, at the same height. That tone is compose's.
""")
