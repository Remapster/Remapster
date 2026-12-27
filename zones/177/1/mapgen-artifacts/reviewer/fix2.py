import json
p='out/review-delta.json'
d=json.load(open(p))
f=[f for f in d["new"] if f["cell"]=="D-12/b1"][0]
f["ids"]+=["wall-8","wall-9","floor-9","wall-25","wall-26","floor-21"]
f["text"]+=" And in C-8 and M-8, where wall-9 and wall-26 cover most of the mouth of the corridor south of the hall and leave about 5 px of it open: there the zone line is at x 390 (1658) and the game map ends the stairs at about x 407 (1641 mirrored), just before the corridor."
c=d["coverage"]
c["C-8"]="hall and shadow right; the end of the stairs covers most of the corridor's mouth, see the finding at D-12"
c["M-8"]="as C-8, mirrored: the end of the stairs covers most of the corridor's mouth, see the finding at D-12"
c.update({"F-13":"oval room, corridor and hall follow the data","G-13":"stairs end over the hall and cross no way; exit arrow starts past the hall","F-14":"foot of the hall, clean","G-14":"the stairs lie right over the corridor between hall and round room, so only its two mouths and the dashes show, as on the game map"})
json.dump(d,open(p,"w"),indent=1)
