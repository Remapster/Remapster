import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="All five remarks of this ticket are on the map: the low walks, the raised way east of the middle room and the middle gate are shut with clean wall lines, and the four round holes show their ledges and one red arrow each. Every other way is open and nothing else got lost. Only one older finding for compose stays open: the way to the Keep has no height tone."
d['remarks']={
"cartographer:low-walk-grilles":"followed: wall-49 to wall-52 cross the four low walks at x 998 from line to line, floor on both sides; stairs, underpasses and the raised walk stay open",
"cartographer:middle-room-east-grille":"followed: wall-53 crosses the raised way at x 986, y 986 to 998; the low walk under it, both stairs and the way west stay open",
"cartographer:east-gate-middle-shut":"followed: wall-54 shuts the way at x 1176, its side walls and floor reach it, nothing is drawn behind; both low side ways are open",
"cartographer:tower-ledges-in-holes":"followed: three light ledges in each hole, the dark only between them, the circles whole, the corner without a ledge is the one named for each",
"decorator:tower-drop-arrows":"followed: one red arrow at each hole, from the ring's floor over the rim into the dark, clear of the ledges"}
d['changes']=[
{"id":"F001","status":"open","why":"Fixed in part. The top of the west hall is now lighter, going shade by shade, and the low ends of the north and south ways are darker. The way to the Keep (F-8, x 750 to 829) still has the plain tone #f1daa4 from end to end, though it climbs from 24 to 47 yalm, higher than the hall's lighter middle at 42. Right: it gets lighter towards the west in the same shades."},
{"id":"F002","status":"fixed","why":"At zoom 12 no darker band is left at x 1151 on either side way; the colours beside each other differ by 2 of 255 at most."},
{"id":"F003","status":"fixed","why":"The wall at y 977 to 979 now fades evenly to the paper colour by x 1201, and no pale strip lies past it."}]
json.dump(d,open(p,'w'),indent=1)
