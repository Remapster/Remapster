import json, pathlib
O = pathlib.Path(__file__).resolve().parent.parent / "out"
h = json.loads((O/"handoff.json").read_text())
new = [
 {"applies_to":{"box":[1298,350,1408,426]},"for":["decorator","reviewer","editor"],"id":"closed-palisade-j3",
  "text":"A palisade (saku_00, saku_01) shuts the way at J-3 from the north rock at (1298, 411) to (1303, 418); a large rock fills the rest to the south edge at (1303, 424). The map ends there as a closed wall. All land behind it is left out on purpose (E-11, F005), and the cave at K-3 went with it: gone-exit-k3 asks for that way to be closed, and it now is closed earlier, at the palisade. The texture, and the game map where it shows that land, are no reason to draw it: no floor, trees, landmark, name or arrow there. That includes the beastmen's hut at (1335, 409)."},
 {"applies_to":{"box":[1344,712,1480,768]},"for":["decorator","reviewer","editor"],"id":"closed-caves-k6",
  "text":"Changed without a finding: the two caves at K-6 are taken out, and the wall runs past where their mouths were, (1350, 730) and (1445, 764). Rocks that are new in this zone (gu_i04_h, gu_i01_h; places 38 and 71) lie across both mouths, 3 to 5 yalms above the field in the height map with no gap seen, and reachable.geojson stops at them. So nobody gets in, as at J-3, and E-11 leaves out what lies behind. Earlier rounds, and the surveyor's note caves-no-exit, took the caves for ones that people can walk into. gone-exits-k6 asks to draw their ends where the ground ends; I read that as the ground people reach. If the editors want the short closed caves back, or somebody gets over the rocks in the game, they are floor-25, floor-26, wall-88 to wall-91, wall-93 and wall-94 of the last drawing. No arrow, name or landmark for them."},
 {"applies_to":{"box":[1040,700,1345,1080]},"for":["reviewer"],"id":"zegham-terraces",
  "text":"The brief lists large pieces of Zegham Hill as out of reach. In stops.png these are nearly all the steep faces between the terraces, and the terraces themselves are reached, so they stay floor with ledges, as in the approved original. One larger piece is the ridge east of the summit, near (1303, 896), which stands about 5 yalms above the ground at ledge-1. It is floor in the original too and is left as it was."},
]
out=[]
for e in h:
    if e["id"]=="caves-covered": out += new; continue
    if e["id"]=="watchtowers":
        a=" A beastmen's hut stands at (1335, 409)."; assert a in e["text"]; e["text"]=e["text"].replace(a,"")
    if e["id"]=="small-things-left-out":
        a="the palisade pieces at J-3 that people walk past"; assert a in e["text"]
        e["text"]=e["text"].replace(a,"the short palisade pieces at J-3 west of the closing line, which people walk round")
    out.append(e)
(O/"handoff.json").write_text(json.dumps(out,indent=2,ensure_ascii=False)+"\n")
(O/"replies.json").write_text(json.dumps([{"id":"F005","reply":"fixed","text":"The map ends at the palisade: a built line from (1298, 411) to (1303, 418), then the west foot of the rock down to (1303, 424), as part of wall-4. Everything behind is out: the floor, those parts of wall-1 and wall-4, and the covered way at K-3. The handoff closed-palisade-j3, for the editor too, says that the cave went with it, and small-things-left-out is corrected. The same fault was at K-6: new rocks lie across both cave mouths and the reached floor stops at them, so those two caves are out as well (handoff closed-caves-k6).",
 "changed":["wall-95","wall-1","wall-4","floor-20","floor-24","wall-86","wall-87","wall-92","floor-25","floor-26","wall-88","wall-89","wall-90","wall-91","wall-93","wall-94","wall-t741c4.1","wall-6"]}],indent=2)+"\n")
(O/"report.md").write_text("""# North Gustaberg [S], map 88/0: cartographer, round r0

One finding, and the same fault in two more places. The rest of the drawing is unchanged.

## Finding

- **F005**, J-3: fixed. The map ends at the palisade, from (1298, 411) to (1303, 418), and at the west foot of the large rock down to (1303, 424). The land behind it is out, with the cave at K-3.

## Remarks

- **gone-exit-k3**: the way is closed, now at the palisade, because nobody gets as far as the cave.
- **gone-exits-k6**: both ways are closed, now at the mouths. Until now the two caves were drawn as short covered ways with a line across the far end. Rocks that are new in this zone lie across both mouths, and the reached floor stops at them, so the caves are out (E-11). No finding asked for this.

## Left as it was, on purpose

- The closings at E-7, E-11 and H-11, and the foot of the gorge with its paler lines (F-03).
- The terraces of Zegham Hill: people reach them; what the brief lists as out of reach there is nearly all steep faces.
- `ledge-1`, whose place in the drawing order the original changed: the line itself is here, beside a drop of about 5 yalms. The sandbox does not show the original's order, and the order changes nothing in how the line looks.
- What the final checks still list: three loose ends of the ramp at F-9, the door at F-7 (it stands open between the gate's halves), and small drops with no line. None is at a place changed now.

## Unsure

- K-6: whether the editors want the two caves gone or kept as short closed ways. That nobody gets over the rocks comes from the height map, the 3D pictures and the simulated walker; nobody has tried it in the game.
- The ridge east of the summit of Zegham Hill, near (1303, 896), is out of reach in the data but is floor here, as in the approved original.
- The gorge: whether it counts as land behind a closing, because its exit at C-8 is lost.
- The brief speaks of the trims `land` and `gorge`, but the sandbox has only one, `L0`, and it does not show the foot of the gorge. The gorge could not be checked again in this round.
""")
