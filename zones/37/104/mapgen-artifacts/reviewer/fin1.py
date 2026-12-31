import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The map is right and easy to read. In both towers the three beams are now closed outlines with bare paper inside, and the shelves nobody reaches step back with paler lines. Only the square ends of the rails are left, for compose."
d["coverage"].update({"I-8":"south-east gate unchanged, open 24 px, the clear width between the jambs","J-8":"south-east corner of the hall unchanged, clean"})
d["new"]=[]
d["changes"]=[
{"id":"F001","status":"fixed","why":"In both towers the three arms have no floor any more. Each is a closed outline with bare paper from the disc to the outer wall; the disc is closed at their roots and the north shelf ends at the northern beams. The short lines lint calls stubs are the ends of these outlines."},
{"id":"F002","status":"fixed","why":"The outer lines of the west, east and south shelves are paler in both towers, the outline of the pits and the ends of the beams stay full, and the north shelves keep full lines."},
{"id":"F003","status":"open","why":"The north ends of wall-23, wall-24, wall-53 and wall-54 are still cut square at full width in the finished map."}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
r=r.replace("# Review r0, map","# Review r1, map").replace("The hall, gates, ramps and discs are right. The arms round both discs are the one real fault.","The faults of r0 at the beams and shelves are fixed in both towers. Only the square rail ends (F003, low, compose) are open.")
r=r.replace("Looks open past the arm; in the data a beam at 84 yalm shuts it. Raised.","Raised in r0; now the beam shuts it on the map too, and the shelves behind are paler.")
r=r.replace("Looks open; the arms are a step of 1.5 yalm and carry a fin. Raised.","Raised in r0; now the disc is closed at all three beams, and its only way is the ramp.")
r=r.replace("Raised with the west ones.","Fixed with the west ones.")
r=r.replace("`drops` lists nothing at the arms. I found them by the heights `mg view` prints.","`lint` lists eight stubs of 12 px: they are the ends of the beams' outlines, and right.\n- `reach` lists the cut-off shelves as islands: right, as nobody gets there on foot.")
open('out/report.md','w').write(r)
