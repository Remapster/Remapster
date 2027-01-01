import json
g="the gap between the two blocks of %s is open floor, though door %s stands shut in 3D from side to side: F for R-03. The rest of the way is right."
c={
"S1":"west edge of the new north area, one clean wall; right",
"S2":"the way in from G-5 is open and clear; the two boulder circles lie in the gap of door _2i4 and cover most of it, as the rocks do in the game",
"S3":"north area closed all round, road on its track, two small rocks as closed outlines; right",
"S4":"north bay and its rock are closed and clean; right",
"S5":g%("gate.rolanberry","_2i0"),
"S6":"hut on the south bank, clear of the way; sheet: height and texture show it there. The fences and posts of place 13 are too small to draw",
"S7":"tower drawn on open floor, old guard house and its name gone, pool edge meets the walls; right",
"S8":"no change drawn: the sheet shows only the same banks and ways as the original; the new objects are small and off the floor, so leaving them out is right",
"S9":"the maw's leader ends on its round hollow in the height map, as on the original; place 14 is a small tower past the bank, rightly left out",
"S10":"new bay and its road lie as in texture and heights; places 10 and 17 are small things on the bank, rightly left out. The gate at its south end is in S15",
"S11":g%("gate.beadeaux","_2i1"),
"S12":"wall-10 closes the way at the palisade and nothing is drawn behind it (E-11); right",
"S13":"place 11 lies on the bank top in the sheet, no floor and no way there; rightly left out",
"S14":"the way past the exit bends west and fades, the arrow points south below it; right. A short fence at about 850,1419 takes a quarter of the way, rightly left out",
"S15":g%("gate.grauberg-west","_2i3"),
"S16":g%("gate.grauberg-east","_2i2"),
"whole":"beside the original, the game map, the texture and the floor: no further way, wall, road or water differs. All four exit arrows point out of their ways and each name is the nearest to its tip. Only the shut gates are missing",
}
for k in c: c[k]=c[k].replace("F for R-03","new finding, R-03")
t=("All four gates stand shut across the only way to their exit, but the map shows an open gap of 6 px between two blocks, so a player thinks the way is free. mg view from both sides shows a grille in the stone arch of _2i0 at K-4 (1425,547), and from the front a spiked leaf from side to side in _2i1 at K-10 (1456,1338), _2i2 at H-11 (1072,1436) and _2i3 at G-11 (849,1408). R-03 (2026-12-31) wants a gate that stands shut across an open way as two thin lines.\n"
"Right: at each gate two closed rm-f-ink shapes on decorations, each 1.5 px thick, straight from west to east across the gap, with 2.5 px between them, as the way is narrower than 12 px there. They run from the inner edge of one block to that of the other and touch both: x 1422 to 1428 for gate.rolanberry, 1453 to 1459 for gate.beadeaux, 1069 to 1075 for gate.grauberg-east, 852 back to 846 for gate.grauberg-west. Centre each pair on its door's y, moved by up to 1 px where a line would else stick out past the blocks. Leave the space between the lines plain: these gates open when a player examines them, as the ticket says. The blocks, walls and floor stay as they are.\n"
"Also in: K-10/d4, H-11/d3, G-11/a2.")
d={"format":"remapster-review-delta/1",
"summary":"The new parts of this zone are in place and the rest is as on the original. What the ticket asks for is not drawn yet: the four gates on the ways to the exits stand shut in the game and still look open on the map.",
"remarks":{},"coverage":c,
"new":[{"role":"decorator","cell":"K-4/c4","box":[1406,540,1444,551],"ids":["gate.rolanberry","gate.beadeaux","gate.grauberg-east","gate.grauberg-west"],"severity":"medium","category":"missing","title":"The four shut gates look like open gaps","text":t}],"changes":[]}
json.dump(d,open("out/review-delta.json","w"),indent=1)
p="out/report.md";s=open(p).read()
a,b=s.split("## Routes",1)
s="""# Review r0 of 90/0

All 16 spots and the whole map beside its original were looked at. There is one new finding, medium, for the decorator: the four gates that the ticket names stand shut in the game, and the map still shows them as open gaps (R-03). `mg view` shows a grille or a spiked leaf from side to side in each. Nothing else is new.

## Routes"""+b
for x,y in [("clear, the gate reads as open.","the way is clear, but the shut gate reads as open: raised."),
("clear, the bay road ends short of the gate.","the bay road ends short of the gate, as it should; the shut gate reads as open: raised."),
("Grauberg [S] (H-12): clear.","Grauberg [S] (H-12): the shut gate reads as open: raised."),
("Beadeaux [S] (L-11): clear.","Beadeaux [S] (L-11): the shut gate reads as open: raised."),
("the gates are drawn there as landmarks, open at the door.","the gates. The walls rightly stay open there; the two thin lines of R-03 are missing (the new finding)."),
("## Unsure\n","## Unsure\n\n- That a player opens the four gates by examining them is taken from the ticket; the data here does not say it. One that needs a key or an item would be golden yellow between its lines.\n- The gaps are only 6 px wide, about 3.5 px between the blocks' outlines, so the two lines will be very short. Look at them at full size once they are drawn.\n- From the south, the gate at H-11 was seen only at an angle; its front view from the north is clear.")]:
    assert x in s,x; s=s.replace(x,y)
s=s.replace("drawn.\n- From","drawn.\n- From").replace("clear.\n\n- Whether","clear.\n- Whether")
open(p,"w").write(s)
