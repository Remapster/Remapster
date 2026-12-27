import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The sunken channels in the two hatch chambers are filled as pits now and no longer look like wall. The two halves follow the data and the game map, with all doors open and all floor in each half reached. Only two low blemishes for compose stay open."
d["new"]=[]
d["changes"]=[
{"id":"F001","status":"fixed","why":"In G-7 and I-9 the channel and both outlets are closed along the chamber wall and filled brown right up to their lines; shape and the floor between them are unchanged."},
{"id":"F002","status":"open","why":"The walls of both corridors still end square at full width, at x 1472 in K-6 and L-6 and at x 1344 in J-10."},
{"id":"F003","status":"open","why":"The faint darker patch below the north door of the east chamber still shows in L-8/c2."}]
json.dump(d,open(p,"w"),indent=1)
r=open('out/report.md').read()
i=r.index("## What I am unsure of")
r="""# Review r1 of map 27/3

The ten cells of this review were looked at. F001 is fixed: the channels are filled as pits. F002 and F003, both low and for compose, are still open. Nothing new was found.

"""+r[i:]
r=r.replace("so I agree with the decorator that they get no water, and ask for the pit fill.","so I agree with the decorator that they get no water. They have the pit fill now.")
open('out/report.md','w').write(r)
