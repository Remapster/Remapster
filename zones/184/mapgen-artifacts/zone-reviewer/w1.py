import json
c=[("F001","All floor and walls are in the built classes, with straight corridors and round halls as arcs, as on the three floors above. Compared with 184/1 at both passages: at (1024, 704) the sides are x 1005 and 1043 here and 1009 and 1039 there, the wider stairs beginning at the seam; at (768, 1088) they are 749 and 787 against 750 and 787. Both are open on both maps."),
("F002","The south-east quarter is plain main floor, open to the east corridor and to the foot of the stairs. The line at x 1216 is the end of the upper flight, 12 yalms over that floor, and is right. No dashes are needed: the west corridor visibly runs under the flight's edge."),
("F003","The stair lines run on over the south-west quarter to the curved ledge, in the same fan, and meet the flight 184/2 draws there."),
("F004","The pillar is a square, 966 to 1082 both ways, as on 184/1 and 184/2."),
("F005","The outline has the same class and paleness as on the other three maps."),
("F006","First Floor stands at (1024, 416), in the type and size of Basement on 184/15."),
("F007","Second Floor stands at (1024, 416), in the type and size of Basement on 184/15."),
("F008","Third Floor stands at (1024, 416), in the type and size of Basement on 184/15.")]
json.dump({"format":"remapster-review-delta/1","summary":"All eight findings are fixed. The four maps now look drawn by one hand: built walls and floor, the same pillar and tower outline, a floor name on each. The passages and stairs line up and are open from both sides. Nothing new.","new":[],"changes":[{"id":i,"status":"fixed","why":w} for i,w in c]},open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Zone review r1, 184 Lower Delkfutt's Tower

All eight findings are fixed, nothing new. Still unsure of:

- **West end of the basement corridor, 184/15 at (576, 896).** It is open and stops square at the edge of the data. No exit, passage or other map is listed there, and the game map draws no corridor. Somebody who knows the zone should say where it leads.
- **Way up to the next zone.** exits.json lists only Qufim Island. The two small platforms on 184/3, at (854, 810) and (810, 1238), look like warps; I could not check where they lead.
- **Floor names.** They stand beside "Map #1" and so on. If the editors want only one of the two, it is the same change on all four maps.
""")
