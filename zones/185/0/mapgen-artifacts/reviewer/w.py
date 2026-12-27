import json
c={
"S1":"Manor room, name and leader gone; wall-17 closes the porch at the shut door. Forecourt and steps stay.",
"S2":"House room gone, the street wall runs straight past its door behind the walkway.",
"S3":"Three house rooms gone, one unbroken wall behind the walkway.",
"S4":"Tavern room and name gone; wall-45 closes the balcony's back and meets both ends.",
"S5":"wall-t223bb runs across the whole Residential opening. No floor, label or arrow behind it.",
"S6":"House room gone, the wall runs on behind the walkway.",
"S7":"Guild and sundries rooms and names gone, walls closed. The landing's edge now meets wall-46, so F001 is fixed; the small corner south-west of it is lower floor.",
"S8":"Grocery and the room at F-9 gone with the grocery's name; walls run through, stairs stay.",
"S9":"wall-53 closes the north way over its full width; passage, dashes, name and arrow behind it are gone. The raised ground beside it is on the square's side and stays.",
"S10":"Both shops gone with names and leaders, the wall behind the walkway is closed. New ground at K-7 is a strip at the house front, too small to draw.",
"S11":"Room at M-8 gone, wall-5 runs through to the walkway's end.",
"S12":"Two house rooms gone, the wall behind the walkway is closed; the stairs up to it stay.",
"S13":"wall-47 closes Westgate from side to side. The tunnel's floor, pale sides and dashes are gone, so F002 no longer applies.",
"S14":"wall-50 closes Eastgate, a mirror of Westgate; nothing is left behind it.",
"S15":"Stables' name and leader gone (N-15), the gold shape and the outline behind it stay as on the game map. New ground is inside the gold shape or a tiny niche.",
"whole":"Beside the original only rooms, their names, the four exits and what lay behind them are gone. Game map and street texture show no other change. The flagged label spacing and the auction leader are the original's."}
json.dump({"format":"remapster-review-delta/1",
"summary":"The map has what the ticket asks: all four closed ways end at a wall with nothing drawn behind, and the buildings nobody can enter have lost their names. The rest is as in the original. No new findings.",
"remarks":{},"coverage":c,"new":[],
"changes":[{"id":"F001","status":"fixed","why":"The landing's edge runs from (540, 1018) to (554, 1026) and ends on wall-46; the lower floor beside it now reads as separate."},
{"id":"F002","status":"fixed","why":"The dashed and pale sides behind the three closed gates are gone altogether (E-11), so nothing is left to differ in strength."}]},open("out/review-delta.json","w"),indent=1)
