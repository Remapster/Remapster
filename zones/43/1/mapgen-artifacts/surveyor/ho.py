import json
def e(i,t,b,f=("cartographer","reviewer")):
    d={"id":i,"for":list(f),"text":t}
    if b: d["applies_to"]={"box":b}
    return d
L=[
e("caves-below","The caves under the plateau are on the caves trim only, the plateau over them on the field trim. The caves have three mouths into the open valleys: west at (232,233), north at (251,199), east at (280,216). The arm at (243,211) is a dead end. The game map does not draw these caves, but the data says players reach them.",[232,198,281,238]),
e("north-tunnel","A tunnel leads from the valley at (280,179) under the high path at (283,167) to a round basin at (280,152). The basin is open to the sky, but the tunnel is its only way in. Tunnel and basin are on the caves trim. In the field trim the square of land round the basin is scenery: take no wall from its straight edges.",[272,144,288,181]),
e("hut-tunnel","The hut on the plateau has a tunnel at its south door, down through the south hill (35 to 20 yalms) to an opening high in the hill's east side at (302,264). It is on the field trim. The game map draws this hill closed, without the tunnel.",[262,256,304,268]),
e("broken-bridge","At the tunnel's end only the stumps of a rope bridge are left, one on each side of the valley, with nothing between: draw no bridge. The tunnel beyond, from (315,264) to (352,264), is floor nobody reaches; the game map does not draw it and no trim shows it.",[301,256,353,268]),
e("side-caves","Short dead-end side caves (about 7 map units long) open off the valleys. Seven are on the field trim: (247,162), (238,199), (202,274), (238,282), (265,290), (265,350), (278,350). Three lie under other floor and are on the caves trim: under the hut (263,251), under the south hill (282,263), under the rock pillar (296,196). A dark hole at (138,246), the west end of the river, looks like one more. The game map draws none of them; the data has them as floor people reach.",None),
e("palisades","The two southern paths end at a palisade across a tunnel mouth, seen in the 3D view: at about (312,341) and (278,361). The tunnels behind, to (312,384) and (240,361), show in the pictures but nobody reaches them. The game map ends both paths there.",[238,338,320,386]),
e("roofs-cut","The field trim takes away the roofs of the two round huts, at (267,253) and (203,306), so that their floors show, and the crowns of the wood at (246..285, 295..350): the dots left on the ground there are trunks, no walls. The game map draws neither hut roof.",None),
e("earth-bridge","At (184,249) the path crosses the river on an earth bridge at 10 yalms. The river bank runs on under it; that piece of bank is on the caves trim.",[181,245,188,253]),
e("rope-bridges","Two rope bridges at about 30 yalms, (295,181..194) and (281..292,206..218), join the rock pillar to the high path and the plateau. The valley floor runs on under both; the strips the bridges hide are all that is missing of it.",[279,178,303,219]),
e("back-valley","The south-west valley with the pond, behind the hut's door _171, is a separate piece of floor in the data, but it is open ground and the game map draws it as street: draw it as floor with walls, not as a room.",[181,302,208,331]),
e("tile-edges","Straight edges in the pictures at x or y = 144, 160, 176, 192, 208, 240, 256, 272, 288, 352 are the edges of land pieces that were kept or cut, not walls. Traced lines along them are to go.",None),
]
json.dump(L,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Survey of 43/1, Diorama Abdhaljs-Ghelsba, round r0

The cover passes: field 99.75 %, caves 99.97 %, the whole floor 99.76 %. There was no feedback and no finding, so no replies.

## The trims

- **field**: the open ground, the plateau, the bridges, both huts, seven side caves, and the tunnel from the plateau hut through the south hill. Everything more than 3 yalms over the floor is cut: tree crowns, tent roofs, the hut roofs, the rock over the side caves and the tunnel. The hill over the plateau's caves and over the north tunnel is kept, since the caves trim shows what is under it. Two pieces of land at the river are kept, because the cut had opened gaps in the river.
- **caves**: floor that lies under other floor: the plateau's caves, the north tunnel with its basin, the side caves under the hut, the south hill and the rock pillar, and the river bank under the earth bridge.

Wall lines: the default settings, previewed for both trims.

## Floor no picture shows

- Hilltops and roofs: left out, nobody reaches them.
- The tunnel east of the broken rope bridge, (315,264) to (352,264): left out, nobody reaches it and the game map does not draw it.

## Unsure

- The game map draws none of the caves, tunnels or side caves. The data says players reach them, so they are shown. Whether the event uses them I cannot tell from the data.
- The north basin has no counterpart on the game map either.
- The two southern tunnels behind the palisades show in the field picture though nobody reaches them. I left them, since the handoff explains them.
- In the field picture, kept land ends in straight edges. Some lines are traced there, for the cartographer to cut.
""")
