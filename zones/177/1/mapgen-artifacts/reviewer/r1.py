import json
p='out/review-delta.json'
d=json.load(open(p))
f=d["new"][0]
f["title"]="Six exit stairs open onto the floor far below them"
f["ids"]=["wall-31","wall-39","wall-36","wall-43","wall-8","wall-9","wall-25","wall-26","wall-79","wall-80","wall-85","wall-86"]
f["text"]=("The stairs in F-4 now stop at the corridor's north wall (y 472), but wall-31 only runs on to x 797 and wall-39 ends free at x 809. The gap of about 9 px between them has the look of a doorway into the corridor. In C-8 the stairs end wide open (x 408, y 1047 to 1065) right at the mouth of the corridor, and read as the way down into the hall. In truth the floor there lies 24 yalms below, and nobody gets from one to the other. "
"A drop like that has a line (W-05), and the game map draws one across the end of these stairs. E-01 asks for an open wall at an exit, but here what lies past the end is the drop and not the way out; the arrow shows the exit, and in D-12 and L-12 the corridor's wall closes the same end already. Right looks like this: one straight wall line across the end of the stairs, from side wall to side wall. "
"F-4: wall-31 runs on along y 472 to wall-39. C-8: a line at x 408 from wall-8 to wall-9. Also in: J-4 (wall-36 to wall-43, y 472), M-8 (x 1640, wall-25 to wall-26), G-13 (y 1694, wall-79 to wall-80) and I-13 (y 1694, wall-85 to wall-86). The corridors and halls stay as open as they are now. The stairs in D-3 and L-3 have no floor below their end and stay open. "
"I let the ends in C-8, M-8, G-13 and I-13 pass in the review before and only named them in my report; now that the stairs stop right beside the corridor, the misreading is plain.")
d["coverage"].update({"C-7":"deck, oval room and corridor as before","C-8":"the corridor's mouth is open at full width now; the stairs' open end reads as a way into the hall, see the new finding at F-4","D-8":"east lobe and arrow as before","G-13":"stairs end open over the hall, see the new finding at F-4","I-13":"stairs end open over the hall, see the new finding at F-4"})
json.dump(d,open(p,"w"),indent=1)
