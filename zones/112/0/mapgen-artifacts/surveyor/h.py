import json
C="cartographer";R="reviewer"
def e(i,f,t,b=None):
    d={"id":i,"for":f,"text":t}
    if b:d["applies_to"]={"box":b}
    return d
H=[
e("tunnels",[C,R],"The trim opens the tunnels by removing the rock over them. The game map does not show them openly, or only their mouths, so they are candidates for covered ways (E-08). Map units: north x 284, y 163 to 181; north-east (316, 203 to 213), then (323 to 333, 194 to 197) and (332, 179 to 193); east (323 to 333, 235 to 238) and (332, 238 to 245); south x 284, y 307 to 317; south-west (220, 323 to 333), (211 to 220, 331 to 334), (212, 334 to 341); east side of the southern loop x 236, y 299 to 309. White strips beside them and their straight edges are the trim's boxes, not walls."),
e("uleguerand-mouth",[C,R],"The way to Uleguerand Range runs under a ledge people also walk on. The ledge is at 35 to 38 yalm, the way under it at 20 to 27. The way enters at about (188, 215.4), runs north under the ledge to about (188, 213), then east in the open cut to (197, 212). The trim shows the ledge, so about 2.5 square map units of the way below are hidden in every picture. Draw the ledge over it; the way goes on below (F-07).",[186.5,210.5,197.5,216]),
e("castle-bridge",[C,R],"The bridge to Castle Zvahl Baileys, x 116 to 133, y 234.6 to 237.4, is walkable floor. The trim removes the part of the great tower and of the gate that stands over it, with a clear strip on both sides. What is left of the tower round it, and the four smaller towers and their two arms, are scenery. The game map draws neither bridge nor castle.",[105,218,134,254]),
e("cut-cliffs",[R],"Cliff tops the game map draws may be broken where the trim's boxes cross them: near (284, 172) over the north tunnel, near (331, 191) and (331, 197) over the north-east tunnel, near (217, 330) over the south-west tunnel. They lie above tunnel floor. On both sides of each box the cliff still shows in the pictures."),
e("mountain-rings",[C],"The four curved bands of rock near (125, 205), (190, 185), (118, 275) and (190, 295) are far mountains nobody reaches. The short wall lines on them are texture edges, not walls."),
e("cliff-gaps",[C],"Some natural edges have no wall line or a broken one: the shore of the field in the east, x 300 to 312, y 235 to 272; parts of the mesas at (238, 230) and (272, 245); cliffs away from the floor, such as the ring at (256, 192). They show in the pictures and on the game map; take them from there."),
e("field-objects",[C],"The oblong objects with stones round them on the field, such as (217, 238), (224, 266), (240, 263), (263, 272) and (242, 280), stand on the snow and hide no floor of note. The trim leaves them; most of their wall lines are clutter."),
]
json.dump(H,open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Surveyor's report, map 112/0 (Xarcabard), round r0

## The trim

One trim, `field`. All walkable floor is one level, and nearly all of it is open snow. Each cut has its own box and removes what is more than 4 yalm over the floor there:

- the rock over the tunnels: north, north-east, east, south, south-west, and on the east side of the southern loop;
- the rock over the way to Uleguerand Range;
- the rock over the ends of two crevasses, at (157, 208) and (165, 272);
- the tower and gate of Castle Zvahl over the bridge to the Baileys.

One cut over the whole map was tried and dropped: it also took away the mesas and high ground that the game map draws, and left the tunnels closed.

## Cover

COVER

What stays hidden is mostly a thin strip under overhanging cliff edges. The exception is the mouth of the way to Uleguerand Range, about (188, 214), which runs under a ledge people also walk on. It is in no picture; the handoff `uleguerand-mouth` gives its course. A second trim of the whole map for so small a place did not seem worth it.

## Wall lines

`waist_yalm` is 2 in place of 1: 272 lines in place of 297, with 5 % more length and fewer loose ends, and the outlines of the tunnels and mesas are more complete. At 3 the tunnels break up, and from 4 on much length is lost. 0.5, and a longer reach, gave more pieces and no more length.

## Remarks and findings

No feedback and no open findings. The five in `findings.json` are about an older drawing.

## Unsure

- Whether the mouth of the way to Uleguerand Range should have its own trim after all.
- The shore of the field in the east has gaps in its wall lines; no setting tried closed them.
- Whether the tunnels, which lead to no exit, should be drawn as covered ways. That is for the cartographer and the reviewer.
""")
