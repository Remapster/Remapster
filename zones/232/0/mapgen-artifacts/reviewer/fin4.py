import json
p='out/review-delta.json'; d=json.load(open(p))
d["coverage"].update({"G-5":"wall-3 closes the avenue at y 692 and joins both walls; pale lines begin right north of it, the stairs' five lines stay faint","H-5":"airship pier keeps its full lines and is open as before, the north pier beside it is pale; wall-4 joins at (976, 683)","G-6":"square's walls unchanged and joined to wall-3, floor even","H-6":"wall-4 along the pier's south side as before, agency, barrels and rope unchanged","I-5":"airship and the pier's closed end unchanged","J-5":"pale patch at the top of the hall's east wall is still there (F007, compose); Airship Docks clear"})
d["summary"]="A faithful, readable map of Port San d'Oria. The avenue is now closed at y 692, where a rope stops people, and the north pier behind it steps back with paler lines. Both exits and every named place can be reached, and the editors' remarks are followed. One low blemish is left for compose: a pale patch in the water at the top of the hall's east wall."
d["remarks"]={}; d["new"]=[]
d["changes"]=[{"id":"F006","status":"fixed","why":"wall-3 closes the avenue from (934, 692) to (976, 692) and joins both walls; wall-td623d, round the pier and both jetties, has half its strength; the lines south of it and round the airship pier keep their full strength, and the floor is as it was. The wall line is right for the rope: it is a thing that fills the way from side to side (E-01), and the game map draws a line there. No bar is needed."},
{"id":"F007","status":"open","why":"The pale patch is still there, about x 1205 to 1254, y 600 to 690. water.docks is right as it is; the fade is compose's."}]
json.dump(d,open(p,'w'),indent=1)
p='out/report.md'; t=open(p).read()
i=t.index("The map is readable, but"); j=t.index("## Routes")
t=t[:i]+"""The map is faithful and readable. F006 is fixed: a wall line closes the avenue at y 692, where a rope on posts stops people, and the north pier behind it has paler lines. The remarks harbour-water-east, cargo-b-dot and ships are followed, and F005 is fixed.

One low finding is open, F007 for compose: a pale patch in the water at the top of the hall's east wall, about x 1205 to 1254, y 600 to 690.

"""+t[j:]
t=t.replace("# Review r0","# Review r1").replace("Shut by the rope at y 692 (G-5/d4); raised.","Shut by the rope at y 692 (G-5/d4). Raised in r0 as F006, now closed by a line and the pier paler.")
i=t.index("- **The pale patch.**")
t=t[:i]+"- **The rope's line.** It is drawn as a wall line (E-01). E-15, the red-brown bar for a barrier that always closes a way, could be read to fit it too. I kept the wall line, as the game map has one there.\n"+t[i:]
open(p,'w').write(t)
