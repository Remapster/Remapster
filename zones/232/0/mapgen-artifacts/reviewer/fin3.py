import json
p='out/review-delta.json'; d=json.load(open(p)); c=d["coverage"]
s=" The pier is out of reach, its lines must be paler (new finding at G-5/d4)."
for k in("G-3","H-3","G-4","H-4"): c[k]+="."+s
c["G-5"]="the avenue looks open to the north pier, but a rope closes it at y 692: raised. Agency leader and water fine"
c["H-5"]="airship pier joined to the avenue, both flights faint across the climb; the avenue's north stairs lie behind the rope at y 692, raised at G-5/d4"
d["new"]=[f for f in d["new"] if f["role"]=="compose"]
d["new"].insert(0,{"role":"cartographer","cell":"G-5/d4","box":[881,368,1039,696],"ids":["wall-td623d"],"severity":"medium","category":"wrong",
"title":"The avenue looks open to the north pier, but a rope closes it at y 692",
"text":"At the top of the avenue's north stairs a rope on posts runs from wall to wall, x 934 to 976 at y 692. mg view at 954,712 with yaw 0 shows it; the height map has it at 9.5 yalms on floor at 8; barriers.geojson has a face across there; reachable.geojson has the avenue at y 695 and nothing of the pier from y 688 north, its two jetties included; and the game map draws a line across at the same y and lets the pier fade out beyond it. The data has no door or exit there. The map draws the avenue open and the whole pier at full strength, so a player would try to walk north. Right would be: a wall line across the avenue from (934, 692) to (976, 692), joined to both walls (E-01), and the pier kept but stepped back (F-03): the run of wall-td623d from (934, 692) round the pier and both jetties to (976, 683) as a piece of its own with data-unreached=\"1\". Its other runs, south of y 692 on the west side and south of y 683 on the east side, border floor people reach and keep their full strength. The floor stays as it is. The stair line stair-avenue-north-6 lies at y 692 too, so the decorator's line goes under the new wall or is left out. Handoff north-pier calls this floor players walk on; the data does not bear that out. Also in: G-3, H-3, G-4, H-4, H-5."})
d["summary"]="Port San d'Oria is readable, and its exits, rooms, names and the remarks' changes are right: the water reaches the game map's east edge north of the hall's wall, and the dot of Cargo Room B stands clear. One thing misleads: the avenue looks open to the north pier, though a rope closes it at y 692 and nobody gets there. One low blemish is left for compose, a pale patch in the water at the top of the hall's east wall."
json.dump(d,open(p,'w'),indent=1)
p='out/report.md'; t=open(p).read()
def r(a,b):
    global t
    assert a in t,a
    t=t.replace(a,b)
r("The map is faithful and readable. All three","The map is readable, but one way on it is none: a rope closes the avenue at y 692, so nobody gets to the north pier, which the map shows open and at full strength. That is a new medium finding for the cartographer. Earlier reviews missed it, mine included.\n\nAll three")
r("One new low finding goes to compose","A low finding goes to compose")
i=t.index("- Avenue to the north pier"); j=t.index("\n",i)
t=t[:i]+"- Avenue to the north pier and its two jetties: H-5, G-5, H-4, H-3, G-3. Shut by the rope at y 692 (G-5/d4); raised."+t[j:]
i=t.index("- **North pier.**"); j=t.index("\n",i)
t=t[:i]+"- **North pier.** That the rope stops people rests on the game's data and the 3D view; nobody has tried it in the game for this review. F-03 lets a remark leave the pier out instead, which is for an editor to say."+t[j:]
open(p,'w').write(t)
