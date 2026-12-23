import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The hall now reads as it is: both side stairs lead to one walk along the south wall, over the pit, with two ways out to map 9/14. Walls join, every way is open and nothing is left to fix."
d['coverage']['H-9']="the two short ways south start at the openings and fade out evenly; south wall stays whole beside them"
d['changes']=[{"id":"F001","status":"fixed","why":"The walk is one floor from stair to stair, the parapet closes off the pit from x 933 to 1115, and the south wall opens at both passages with a short way that fades out. Nothing ends bare over the pit any more, and the hall's walls did not fade."}]
json.dump(d,open(p,'w'),indent=1)
