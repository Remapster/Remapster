import json
C="cartographer";R="reviewer"
def e(i,f,b,t):
    d={"id":i,"for":f,"text":t}
    if b:d["applies_to"]={"box":b}
    return d
H=[
e("two-trims",[C,R],None,"field is the land with nothing removed. tunnels opens the seven tunnels from above. Its straight-edged cuts beside the tunnels are the boxes of the operations, not real edges: take only the tunnels from it, and all cliffs and hills from field."),
e("tunnels-covered",[C,R],None,"The tunnels run under rock, and the game map shows none of them: covered ways (style guide, Rooms and exits). Map units: west tunnel (204,188) to (204,228), which joins the north-west field to the main field; to the Cloister of Gales from (196,157) north; dead end from (228,172) to (234,163); to Gustav Tunnel from (292,180) to (300,160); to the Valley of Sorrows from the east field (308,260) to (336,260), and from the beach (285,294) to (312,300); to Kuftal Tunnel from (220,316) to (208,332)."),
e("dead-end-tunnel",[C,R],[226,162,238,174],"This tunnel ends in a closed end piece (mesh ri_tua_ed3) at about (234,163). The data lists no exit there, so its end is closed."),
e("north-west-field",[C,R],[192,152,232,192],"The game map does not draw this field, but the data has it as reached floor, through the west tunnel. It holds home point 1 and the way to the Cloister of Gales. Draw it."),
e("hilltops",[C,R],None,"The walkable data counts the green tops of the cliffs as floor, right out to the straight edges of the terrain tiles. They are high ground with cliffs round them, and the game map leaves them out. The real edge is the foot of the cliffs. The straight pink lines along tile edges, and the lines on the outer side of the hills, are no walls of the field. They are still in the count: no operation marks them as not floor."),
e("behind-the-hills",[C,R],None,"Sand strips and lone hills behind the cliffs, such as (216,192) to (240,200), (208,232) to (232,248), (288,264) to (296,280), (192,272) to (208,296) and (296,216) to (312,232), are scenery seen over the cliffs; the game map draws none of them."),
e("shore",[C,"decorator",R],[252,284,288,328],"The data has no water surface here. The sand falls from about -0.3 at y 280 to -4 at y 288 and then to -10: that dark ground is the sea bed. The walkable floor stops at a straight line at about y 289, which is no real edge. The shore follows the bend of the wet sand, about (262,291), (272,291), (277,296), (278,300), (283,300). No wall line stands there; the game map shows sea."),
e("low-ledges",[C],[224,196,258,272],"Rock steps on the open sand, seen in the picture as grey streaks: about (226,246) to (236,270) and (237,229) to (254,224). They have no wall line, and waist_yalm 0.5 or cliff_drop_yalm 0.5 brought none worth having. They fade into sand slopes, so people get round them: draw ledges only where the height map shows a drop."),
e("outpost-house",[C,"decorator"],[215.5,267.5,218.1,270.8],"The grey block is the guard house of the outpost (mesh guard_house). It is no hill and no hole in the floor."),
e("nothing-removed",[R],None,"The trims remove no shape the game map draws. tunnels cuts tunnel ceilings and the hills over them, and field shows those hills whole."),
e("floor-not-shown",[R],None,"Three patches nobody reaches stay hidden, at px (902,910), (1135,1018) and (944,1178). They are ground of one terrain tile buried under the hill of the next."),
]
json.dump(H,open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Cape Teriggan, 113/0: report of the surveyor, r0

## Trims

- **field**: the open land, nothing removed. It targets all floor except the tunnels. Visible: 99.5 %.
- **tunnels**: the seven tunnels, each opened by one `cut` 3 yalms over its floor, inside a box. Visible: 99.5 %.

All floor: 99.5 %; the cover passes. One trim with a cut over the whole map passed too (98.6 %), but it cut away hills in the middle of the field and left the tunnel mouths hidden, so I did not keep it.

No `scenery`, `notfloor` or `tracing` is set. I tried `waist_yalm` 0.5 and `cliff_drop_yalm` 0.5 on field; the line count hardly changed (178 to 177 and 173).

## Still hidden

- Three patches nobody reaches, ground buried where terrain tiles overlap (`floor-not-shown`).
- In field, a strip of hilltop at (200,212) under the next hill, a small one at (229,229), and specks under trees and tufts.

## Remarks and findings

There was no feedback and there were no findings, so there is no `replies.json`.

## Unsure

- The hilltops count as reached floor in the data. I believe nobody gets up there, judging by the cliffs and the game map, but did not prove it. They stay in the count (`hilltops`).
- The shore: there is no water surface in the data, so its line is read from the colour and height of the sand (`shore`). The brief lists a patch of water there, the water command finds none.
- The low ledges on the sand have no wall lines (`low-ledges`).
- What the dead-end tunnel is for (`dead-end-tunnel`).
""")
