import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The drop west of the northern hill now has its one-way arrow, the northern arrow stands clear of the cliffs, and two small rocks are at their place. What is left for a role is one blemish: three more small rocks stand about 3 px off. Two points for compose stay open."
d['changes']=[
{"id":"F001","status":"fixed","why":"A red arrow crosses ledge-2 to the south. Tail and head are clear of the hill, the west cliff and the rocks wall-10 and wall-12."},
{"id":"F002","status":"fixed","why":"The smaller arrow's head stands between the two cliffs and touches neither, with floor between its tip and the rock wall-15."},
{"id":"F003","status":"open","why":"Still so. With the smaller arrow the cliffs are paled less, but ledge-4 is washed out nearly from side to side. The new arrow one-way.west-ledge does the same to ledge-2 where it crosses."},
{"id":"F004","status":"open","why":"Still so: the beach tunnel fades out with no arrow. The decorator's handoff valley-one-arrow says again that a label holds one arrow only."},
{"id":"F005","status":"fixed","why":"wall-19 and wall-20 are small rounded outlines that lie on their rocks in the texture, with a gap to the cliff."}]
d['new']=[{"role":"cartographer","cell":"H-8/d3","box":[1054,1042,1067,1054],"ids":["wall-18","wall-3","wall-17"],"severity":"low","category":"correctness","title":"Three more small rocks stand about 3 px off their place",
"text":"The cartographer's reply to F005 names them. In the texture the rock of wall-18 lies at about (1059, 1043) to (1066, 1053), but its outline is at (1055, 1043) to (1064, 1052). The rock of wall-3 lies at about (899, 659) to (906, 669), its outline at (897, 659) to (904, 667). The rock of wall-17 lies at about (1155, 883) to (1162, 893), its outline at (1152, 883) to (1160, 891), with a flat foot. Move each onto its rock as a small rounded outline, as was done for wall-19 and wall-20, with the hole in the floor; keep a gap to the cliff. wall-21 is near enough and can stay. Also in: G-5, I-7."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r1 of Cape Teriggan (113/0)

The three findings for the roles are fixed. One new low finding is left for the cartographer (three small rocks), and two for compose stay open (F003, F004). Nothing sends the map back.

What I am unsure of:

- Are ledge-2 (west of the northern hill) and ledge-4 (the northern passage) one way in the game? Both now have a red arrow. I measured ledge-2 at 55 degrees or steeper, and the cartographer gives the same for ledge-4, but the walkable data counts both as connected. If people can walk up ledge-4, the way to Gustav Tunnel is open both ways. Somebody who knows the zone should say.
- The steps at the east passage (ledge-5, ledge-6) have open ends by the cartographer's choice. The height map has a gentler place beside ledge-5 (about 45 degrees); at ledge-6 it is less clear.
- The coast beyond the data is taken from the game map by eye. It fits the game map in the pictures.
- The drops check still lists 2391 places with no line. I did not go through them one by one. The tallest are cliff faces, hilltops and tile edges outside the field, and I saw no drop without a line on the drawn floor.
""")
