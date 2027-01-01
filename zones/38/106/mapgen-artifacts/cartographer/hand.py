import json
H=[]
def h(i,f,t,box=None,meant=False):
    e={"id":i,"text":t}
    if f: e["for"]=f
    if box: e["applies_to"]={"box":box}
    if meant: e["meant"]=True
    H.append(e)
for n,b in [("west",[355,643,729,1017]),("north",[839,545,1305,927]),("south",[643,1121,1119,1503]),("east",[1313,935,1695,1498])]:
    h("island-"+n,["decorator","reviewer"],"One of four separate pieces of ground hanging in the open. No floor joins them and no exit is drawn, so its rim is closed all round on purpose. The ground beside it in the picture is scenery at other heights and is not drawn.",b,True)
h("hole-k8",["editor","decorator","reviewer"],"The gap in the ground at K-8 has a closed outline and no fill (W-12). The 3D view shows only its empty background there, over scenery far below. Question for the editor: does one see sky or dark in the game? If dark, it needs data-pit on wall-tcf41d.",[1424,1044,1488,1100])
h("small-gap",["reviewer"],"A gap of about 4 by 2 yalms stays plain floor (W-12, small gaps).",[1414,1090,1434,1102])
for n,x,y in [("west",640,736),("north",1216,640),("south",928,1216),("east",1600,1024)]:
    h("platform-"+n,["decorator","reviewer"],"Stone platform half a yalm high, with four broken pillars at its corners. It is a square of laid floor with no line (W-05). It needs a landmark to be understood."+(" The brief's way out, 'Collect reward and return to', stands here; it opens no wall." if n=="west" else ""),[x-14,y-14,x+14,y+14])
h("towers",["decorator","reviewer"],"Not drawn by me: windmills at (1398,1030), (1535,1094), (556,800); round towers at about (429,908), (822,1300), (846,1326), (1006,1416), (1473,1310). They are solid, on plain floor, and are landmarks for the decorator.")
h("rocks",["decorator","reviewer"],"Rocks up to 3.5 yalms high stand on the floor. The brief wants no outline for them, so their traced lines are left out. The larger ones suit a rock stencil: (1448,1006), (1604,1224), (1387,1405), (758,1204), (1617,1086), (1453,1282), (648,824), (946,1318), (1571,1202), (1440,1031).")
h("leaf-patches",["reviewer"],"The stepped traced lines inside the west and east areas are edges of leaves on flat ground; left out on purpose.")
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report, map 38/106, round r0

There were no remarks and no findings.

**Drawn**
- Four separate pieces of natural ground. Each has a closed natural rim, taken from the traced lines with a few points fewer. There is no exit, so no rim is open.
- The gap in the ground at K-8, as a closed outline without a fill.
- Four stone platforms, as squares of laid floor without a line.

**Left out on purpose**
- The ground beside and between the areas: scenery at other heights.
- Traced lines round leaves, rocks, windmills and towers, as the brief says. The handoff gives the decorator the places of the towers and the larger rocks.
- Wooden decks up a ladder (the brief's level 1).
- A gap of about 4 by 2 yalms near (1422, 1096), which stays floor.
- Remaining drops of about 1 yalm: small steps at pillars, plants and crates.

**Unsure**
- What one sees in the K-8 gap in the game: sky, or dark. Dark would make it a pit with a brown fill.
- The names of the areas are plain directions in the drawing's groups; the data has none. They are not meant as labels.
- There is no game map to compare with.
""")
