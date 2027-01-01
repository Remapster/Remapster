import json
p="out/review-delta.json"; d=json.load(open(p))
d["summary"]="The map reads well and both wishes of the ticket are in it: the four chambers have their bays and the wall steps back to every sealed side gate. Halls, ramps, gates and warp rings can all be followed. Only two low blemishes for compose are left, the unlike ledge ends and the light notch in some shadows."
d["remarks"]={"cartographer:ticket-2026-12-31":"followed"}
d["new"]=[]
d["changes"]=[
{"id":"F001","status":"fixed","why":"All four chambers step out to the back of their bays, at F-7 (704-730, 905-922) and (746-763, 938-964), and stay closed. They match the texture, the heights and the walkable floor. The bay towards the hall ends on the hall's wall at x 670; the 3D view at J-7 shows a window over a sill there, so one shared closed line is right."},
{"id":"F002","status":"fixed","why":"The wall steps back to the gate at all the listed places on both halves, about 11 px deep and 33 px wide, on the gate's face in the texture and height maps. Making (547-580, 798-809) like the recess opposite is fine."},
{"id":"F003","status":"open","why":"Unchanged: ledge-3, ledge-4, ledge-5 and ledge-6 still end in a point, while ledge-t46733 and ledge-te8836 across the same ramps end square."},
{"id":"F004","status":"open","why":"Still there: the balcony's shadow stops near x 656 (east half x 1392), with a light wedge from there to the wall at x 670. The light notches beside the ledges at (742,746) and (742,798), and their mirrors in J-6, are there too."}]
json.dump(d,open(p,"w"),indent=1)
r=open("out/report.md").read()
def sub(a,b):
    global r
    assert a in r,a
    r=r.replace(a,b)
sub("Four findings, all low: two for the cartographer, two for compose.","Regeneration ticket: both changes are in the map, so F001 (chamber bays) and F002 (gate recesses) are fixed. No new findings. F003 and F004, both low and for compose, stay open.")
sub("sealed gates (raised: their recesses)","sealed gates; the recesses of the side gates are drawn now and read as closed niches")
sub("both chambers (raised: their bays)","both chambers, whose bays are drawn now and closed")
sub("- Whether an editor prefers the straight walls at the sealed gates to their true recesses.\n","- The last 7 to 9 px of each chamber bay are a sill 1 yalm high, drawn as floor without a line (W-05). I accept it, as the ticket asks for the back of the bays.\n")
sub("## Checks\n","## Checks\n\n- Drawn floor against the walkable floor: outside the two shafts only slivers under 80 square px differ.\n- 3D view of this run: the window of the chamber at J-7. The other 3D views named above are from the run before.")
open("out/report.md","w").write(r)
