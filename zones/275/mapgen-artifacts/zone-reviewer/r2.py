import json
C=[]
def c(i,s,w): C.append({"id":f"F{i:03d}","status":s,"why":w})
c(9,"fixed","Every corridor is 18 px wide, the bent one and the ways past the four passages too, and all eight chambers are full octagons 54 px across. That is the width on the other fifteen maps, and the passages meet 275/10, 275/11 and 275/14 at the same place. The chamber mouths may stay without wall ends, as on most maps.")
c(20,"open","Open again: the east arrow, drop-long-hall-east, is gone since the last review. Only the west ledge has one now (909, 1108), so the hall looks as if people can drop on one side only. The two ledges are alike, and the same hall on 275/5 and 275/8 has an arrow on both (Z-01, E-09). Right: one arrow on the east ledge too, the mirror of the west one, crossing at about 947, 1108. If the two heads come too close at this angle, turn both steeper, as on 275/5, where they cross the slanted part of the ledges and keep apart.")
for i,m in((21,"The root is still a cross with square ends."),(22,"The root still has four arms."),(23,"Both roots are still stars with six points."),(24,"The root is still a plain circle.")):
    c(i,"open",m+" The map did not come back since the last review, so nobody has had the path yet. It stands in the entry of r1: the path of 275/8 moved to this place.")
c(31,"open","Still so: only 275/1 and 275/2 have a map number under the title.")
c(32,"fixed","Both stair lines are gone and the ramp is plain floor, as in the same hall on 275/3, 275/5 and 275/8. This is no duplicate of F020: that one is about the arrows on the ledges, this one was about stair lines on the ramp beside them.")
json.dump({"format":"remapster-review-delta/1","summary":"The corridors and chambers have one size on all sixteen maps now, and every passage is open and in the same place on both sides. Only low points are left: the roots have a different shape on each map, the long hall of 275/9 has lost one of its two arrows, and only two maps have a number under the title.","new":[],"changes":C},open("out/review-delta.json","w"),indent=1)
o={f["id"] for f in json.load(open("findings.json"))["findings"] if f["status"]=="open"}
print(o-{x["id"] for x in C},len(C))
