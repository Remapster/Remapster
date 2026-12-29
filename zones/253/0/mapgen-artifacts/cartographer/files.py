import json
A=["decorator","reviewer"]
def b(i,f,t,box,**k): return dict(id=i,**({"for":f} if f else {}),text=t,applies_to={"box":box},**k)
H=[
b("gone-i5",A,"The tunnels under this field are gone, and the six holes that dropped into them are closed: the ground is even there. Take away anything drawn for them (names, arrows).",[1032,616,1300,760]),
b("j5-k6-arm",A,"The tunnel from J-5 to K-6 is there still. Its loop of the original is gone: only a short closed arm north of the way is left, drawn closed on purpose.",[1300,648,1400,750]),
b("gone-k7",A,"The tunnels under this field and their three holes are gone. The side way behind the field's south-east corner (L-8) is under solid high land now and is left out; the wall closes there.",[1340,808,1564,1052]),
b("gone-j10",A,"The tunnels along J-9 to J-11, their two holes and the way out in J-9 are gone.",[1276,1084,1368,1372]),
b("gone-h8",A,"Everything past this field is gone: the way behind the frozen waterfall, the way south of the field and all tunnels of the pinnacle with their three ways out. In 3D the rock stands closed behind the ice and along the south side, so the wall is closed there. Door _718 of the brief stands at the waterfall and gets no opening for that reason; the original had one there.",[996,880,1196,1120]),
b("gone-g9",A,"The tunnel from the way out in G-9 south to the ridge's upper storey is gone: this map has no floor at 880,1090 nor at 848,1120 below the snow. The other ridge tunnels are where the original has them.",[840,1076,888,1140]),
b("gone-f12",A,"The way south-west out of this field and its exit are gone. The field's own cliff closes it.",[776,1466,848,1580]),
b("ridge-doors",["reviewer"],"Not settled: whether players get into the ridge tunnels depends on the doors _711 to _717, which the data cannot tell. Their lines stay pale as on the original. If they are shut, the high fields from F-5 to H-8 may have no way up on this map; they stay, as the game map shows them.",[682,1036,916,1240]),
b("ridge-tone",["reviewer"],"The height tone has hard edges on top of the ridge. They are not lines of the drawing: this map's data has the ridge top partly on level 0, together with the tunnels, partly on level 1. Moving the two floor pieces to level 0 made it worse, so they keep the original's level. It is for compose or the data to solve.",[682,1036,876,1240]),
b("high-fields",["reviewer"],"The high fields are cut off for svgq reach by ledges and by covered ways it does not follow; that is the lie of the land, as on the original.",[674,660,1038,1238],meant=True),
]
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Cartographer, map 253/0, round r0

The drawing is that of the original (5/0). I changed only what differs here. There were no remarks and no findings.

## Changed, by row of the brief's table

- **1, 9 (I-5, H-6):** took out the tunnels under the field and closed their six holes. The tunnel J-5 to K-6 stays, with its loop cut down to a short closed arm.
- **2, 13 (K-7):** took out the tunnels, three holes, and the side way at L-8. High land lies over that side way now. The wall closes at the field's south-east corner.
- **3, 12 (J-9 to J-11):** took out the tunnels, two holes and the way out.
- **4, 10, 11 (H-8, I-7):** took out the way behind the frozen waterfall, the way south of the field, all tunnels of the pinnacle and their ways out. The field is closed all round.
- **5, 8 (G-9):** took out the way out and the tunnel from it to the ridge's upper storey.
- **6, 7 (F-12):** took out the way south-west and its exit. The field ends at its cliff.

I checked each closing against the height map, and those at H-8, K-7 and F-12 in 3D too. The heights are even where the holes were. The eight small pits in the west and south-west fields are still in the ground and stay.

## Left as it was

- The tunnels F/G-6 to H-6, L-8 to K-9 and H-11 to I-11, and the other tunnels of Thousandfall Ridge.
- The small cavern with a pool at the end of the lowest ridge tunnel. The table does not list it as different.

## Unsure

- Whether the doors of Thousandfall Ridge (_711 to _717) open here. If not, the high fields may have no way up. I kept them, as the game map draws them, and kept the ridge tunnels pale as on the original.
- Door _718 is in the data at the frozen waterfall, but the rock behind the ice looks closed. I drew no opening.
- The height tone has hard edges on top of the ridge. They come from how the data splits it into levels. I tried another level for the two floor pieces, which was worse, and put it back.
""")
