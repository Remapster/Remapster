import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']='The way from the west ledge up to the terrace by the river is open now, the terrace in the north-east runs on to the river, and the hill south of the ramp is drawn. Ways, camps, river and exits read well. Only the tone of the flat north plateau is still wrong, and that is for compose.'
d['new']=[]
d['changes']=[
{"id":"F001","status":"fixed","why":"No line crosses the way any more. wall-37 follows the rock and tapers out at (600,755), the floor goes through without a seam, and reach no longer lists the west terrace as an island."},
{"id":"F002","status":"fixed","why":"The terrace runs on south-east to the river's bank as on the game map. wall-16 ends on wall-10 and on the bank, with no gap."},
{"id":"F003","status":"open","why":"compose has not changed this: the dark wedge below the mountain still has straight edges on level floor (floor-3). It also goes on over floor-22 east of the river, in I-8 and J-8."},
{"id":"F004","status":"fixed","why":"The hill has floor and is closed in the south-east by the pale wall-101, which meets both walls."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
