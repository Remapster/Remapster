import json
p='out/handoff.json'; h=json.load(open(p))
new=[]
for e in h:
    if e['id']=='north-way-beyond-cut':
        new+=[{"id":"north-way-to-chamber","for":["cartographer","reviewer"],"applies_to":{"box":[144,110,160,157]},
"text":"The way north of the north-west chamber is on this map now, to its end; this replaces north-way-beyond-cut. The pass trim shows all of it. In px: the tunnel is rock, about 14 to 17 wide, from its mouth at (600,622) to the door _4m6 at (608,534). Behind the door is laid floor: a small anteroom, y 512 to 533 and x about 599 to 617, then the opening into the round chamber at y 504 to 508, x 604 to 612 (the walked floor). The mouth is no wall: the rock face across it (mesh kri_robtua_coi1) is only a picture that people walk through. The trim cuts it off; a pale crease from about (588,616) to (602,626) is left on the ground there, and no wall line crosses it. The foot of the open door's leaves shows at y 534: no wall either."},
{"id":"round-chamber-wall","for":["cartographer","reviewer"],"applies_to":{"box":[144,112,160,127]},
"text":"The wall lines of the round chamber are only a few short pieces: do not trace them. Its middle is at px (608,480). Pillars stand round it, with shallow niches between them. The walked floor ends about 24 px from the middle at the pillars and about 27 px in the niches; the picture shows the foot of the niche walls out to about 30 px. The white notches in the picture are the pillars, not openings. The chamber is open only to the south."},
{"id":"chamber-machine","for":["cartographer","decorator","reviewer"],"applies_to":{"box":[149,117,155,122]},
"text":"The shape in the middle of the round chamber is a tall machine (mesh dupricater), solid, and people walk round it. The trim cuts it 3 yalms over the floor, so the picture shows its lower part only: a body about px (602,467) to (614,487), with an arm on each side, in all x 599 to 617. The three wall lines round it are the machine, no wall of the map. Its front faces south, to the door."}]
        continue
    if e['id']=='north-west-hole':
        e['text']="The hollow in the north-west corner of the north-west chamber (D-5) holds water: a pond, no dry pit. This takes back what this handoff said before; the editors looked in the game (cartographer's remark hollows-with-water), and the floor data has deep water at the bottom. The pictures and the 3D view do not show the water, only bare rock going down in steps to about 37 yalms, where the chamber floor is at about 46. Nobody walks in it. Its edge towards the chamber runs, at px, about x 566 y 612, x 568 y 622, x 562 y 630, x 557 y 631, x 548 y 629; on the other sides it ends at the chamber's rock wall, and its outermost points are about x 543 y 605 and x 543 y 620. The rings of wall lines inside are its steps and sides: one edge is enough."
    if e['id']=='removed-shapes':
        e['text']+=" The game map does not draw the tunnel, the door and the round chamber in the north-west; there the cut takes the ceilings, the rock face at the tunnel's mouth and the top of the machine."
    new.append(e)
json.dump(new,open(p,'w'),indent=2,ensure_ascii=False)
