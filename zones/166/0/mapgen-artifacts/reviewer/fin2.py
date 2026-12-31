import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map has what the ticket asks for: the covered way north of D-5, its open door, the anteroom and the round chamber at E-4 with the machine, and the hollow at D-5 is now a pond. The rest matches the game map, with whole walls and every way open; high ground is now lighter. One low blemish is left: the head of the red arrow at E-10 touches the tunnel's west wall."
d['remarks']={
"surveyor:chamber-in-data":"followed: the pass trim shows the floor from the mouth to the back of the chamber, with no rock over it and the machine standing in the middle",
"cartographer:way-to-the-round-chamber":"followed: covered way open at both ends, no fade; door _4m6 a plain gap of 10 px for 9.3 px in the data; anteroom and chamber are laid floor with built walls, one smooth round line open only to the south",
"cartographer:hollows-with-water":"followed: wall-2 is a closed line in its old place, without the pit mark and with no floor inside; its handoff takes back the dry pit",
"decorator:machine-in-the-chamber":"followed: the shape of its foot with paper inside, floor free all round, no name, no arrow at the door"}
d['new']=[{"role":"decorator","cell":"E-10/d4","box":[664,1306,678,1334],"ids":["one-way.ledge-south-west"],"severity":"low","category":"design",
"title":"The red arrow's head touches the tunnel's west wall",
"text":"At half size the head is about 10.5 px wide, and between the wall lines there are only about 10 px free at y 1320. Its west wing lies on wall-te2e15 at about (665.5,1320), its east wing ends at wall-t54790 at about (676,1320), so no floor stays free on either side. E-09 asks for about 2 px on both sides, and L-06 allows a size down to 0.3. Right: a size of 0.3 to 0.35 (34 to 39 px wide by 12 to 14), still across ledge-tfe22d and pointing south, with the head in the middle between the two walls, about x 671. The place, the direction and the ledge are right; the walls and the ledge stay as they are."}]
d['changes']=[
{"id":"F002","status":"fixed","why":"Looked at zoom 12: wall-te2e15 and wall-t54790 now keep their full colour beside the arrow. Only ledge-tfe22d fades where the arrow crosses it, as E-09 asks. The size of the head is a new finding for the decorator."},
{"id":"F003","status":"fixed","why":"The ground at the Beaucedine Glacier end and in the north-west chamber is now clearly lighter than the main floor, and the tone goes up in soft steps along the climb."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 166/0, Ranguemont Pass (regeneration ticket #1163)

All 39 cells were looked at. The map has what the ticket asks for: the covered way north of D-5, the open door, the anteroom and the round chamber at E-4 with its machine. The hollow at D-5 is now a pond. All four changed remarks are followed. F002 and F003 are fixed. One low finding is new: the head of the red arrow at E-10 touches the tunnel's west wall.

## Routes

- East Ronfaure to the east hall, by G-12, F-12, F-11, F-10: open; both hall doors read as openings.
- East Ronfaure to the west hall, by F-11, E-11, E-10: the ledge and red arrow show that this way works only southward. Raised: the size of the arrow.
- West hall to the junction, by D-10, D-9, E-9: open.
- East hall to the junction and the main chamber, by F-9, E-9, F-8, G-8: open.
- G-8 to the two eastern dead ends, by H-9, I-9, then I-8, J-8 or I-10, J-10: both end in closed chambers, as on the game map.
- G-8 to Beaucedine Glacier, by G-7, H-7, H-6, I-6, J-5, K-5, L-4: open; name and arrow are clear.
- G-7 to I-6 by the northern loop, F-7, E-6, F-6, F-5, G-5, H-5, H-6: open.
- E-6 to the round chamber, by E-5, D-5, E-4: the dashed way starts at an open mouth and ends at the open door. The machine reads as a thing to walk round.

## Unsure

- **Dark sheets** in the chambers at (704,800), (800,1088) and (1248,1280): the data flags them as water, and the brief's table "Hollows with water" lists four spots of 2 to 3 square yalms at their edges (F-6, F-9, J-10, E-6). W-12 read to the letter would make them ponds. I raised nothing: they are too small to draw, lie at the foot of the walls, the main way crosses the sheet at (800,1088), and the remark asks for D-5 only and to leave the rest. An editor may decide otherwise.
- **The pond and the rock face at the mouth**: neither shows in the pictures or on the game map. I go by the remarks and the floor data.
- **The machine**: I could not compare it with the eight other maps the remark names, as they are not in this folder. Its shape fits the texture here.
- **Small drops**: the tool lists 26 beside walked floor without a line. I measured some of them; those were the machine, the mouth of the tunnel, or steps of about 1.4 yalm in rough ground. I did not measure all.
""")
