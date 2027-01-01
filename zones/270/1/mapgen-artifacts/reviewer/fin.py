import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The cave net is complete and reads well: every way is open, all five exits have their names and arrows, and each of the five climbs has its line and two-way arrow. The two rock doors of the remark are shut by walls, and what lies behind them has paler walls. The label Yorcia Weald still crosses one short piece of wall, which is accepted, as no better place exists."
d['remarks']={"cartographer:two-doors-are-walls":"followed"}
d['new']=[]
d['changes']=[
 {"id":"F001","status":"fixed","why":"The low dead end is now darker (#e7c580) than the floor east of the ledge (#f2dfb3), and the shadow lies along the west side of ledge-t57022, on the low ground."},
 {"id":"F003","status":"accepted","why":"The decorator is right: N-03 does not let the name of an exit take the type of a building, and no clear spot in its own size lies near the road's end. The label covers one short piece of wall-t7d3e2, both stay readable, and it is plain which exit it names."}]
d['coverage']['G-6']+="; the hollows in the floor data at (911, 844) in the hall below are small mushrooms, rightly left out"
d['coverage']['J-8']+="; the unseen wall at (1325, 1064) is a group of small mushrooms, rightly left out"
d['coverage']['L-13']+="; the drops listed at (1570, 1600) are a narrow root shelf along the wall (W-05)"
d['coverage']['F-14']+="; the drop listed at (800, 1833) is a narrow root shelf along the wall (W-05)"
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of 270/1, Cirdas Caverns

All 133 cells looked at; no new finding. The remark two-doors-are-walls is followed: a wall closes each of the two rock doors, and the ways and rooms behind them have paler walls. The rock door near (709, 1212) is open, and `svgq.py doors` finds every other door open. F001 is fixed. F003 is accepted.

## Routes

- Woh Gates to the western caverns: D-3, E-4, D-5, D-6. The climb at E-4 has its two-way arrow; without a shadow at its foot it reads through the arrow alone, as accepted in F002.
- Western caverns to the shut north room: F-6, G-5, G-4, F-4. The way ends at a wall, and the pale walls behind show that nobody gets there.
- Western caverns to the shut west cave: E-10, D-10, D-9, C-9. The same, and just as plain.
- Western caverns to Dho Gates: E-11, D-12, D-13, E-14. The climb at D-13 is plain.
- North halls to Moh Gates: G-4, H-3, I-3, J-4, K-4, L-5, M-5, N-4. Nothing raised.
- G-7 to Yorcia Weald: climb at H-8, hall at I-8, river at I-7, exit at J-7. The river cuts the way on purpose; people cross by watercraft, which the map does not say.
- Middle hall to the south: I-9, climb at I-10, J-10. The dead end at H-9 has its climb too, and its low side is now the darker one.
- Eastern caverns to Sih Gates: K-10, L-11, L-12, L-13, M-14. Nothing raised.
- Junction at L-11 to the ring of caves: M-11, N-11, N-12, M-13. Nothing raised.
- Big hall to the southern loop: G-11, F-12, F-13, F-14, G-15. Nothing raised.

## What I am unsure of

- **Yorcia Weald label (F003).** It still covers a short piece of wall at I-8. I accepted it because the style guide allows no smaller type for an exit; an editor may see that otherwise.
- **River (I-7).** The game map shows plain ground there. The water rests on the surveyor's reading of the picture and on the watercraft marker.
- **Height tone.** The floors at -30 and -20 have nearly the same colour, and only -10 is clearly lighter. I raised nothing, as the style guide asks for little change on a map with little height.
- **Southern loop (G-15, H-15).** Its south wall lies up to 14 px north of its true place, to stay inside the frame.
- **Drops.** The tool lists 54 without a line. I looked closely at two of the tallest places, (800, 1833) and (1570, 1600): narrow root shelves along the wall. The rest are mostly under 2 yalms; I judged those from the list and the cell pictures only.
""")
