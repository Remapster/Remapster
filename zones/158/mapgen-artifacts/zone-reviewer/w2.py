import json,re
json.dump({"format":"remapster-review-delta/1","summary":"The six maps look like one hand and fit where they meet. The turning stairs of 158/6 and the short flight on 158/3 now have their step lines, as on the other maps. Nothing is open.","new":[],"changes":[
{"id":"F017","status":"fixed","why":"Step lines run round the whole ring from the shaft to the outer wall, like those on 158/4 and 158/5, and the way into the corridor is open. No duplicate of F015, which is about the tower outline; that one is still fixed."},
{"id":"F018","status":"fixed","why":"Four step lines cross the way up between the side walls, as on 158/1, and the way is open. No duplicate: F014 is about the tower outline and F016 about the shape of the platform; both are still fixed."}]},open('out/review-delta.json','w'),indent=1)
r=open('out/report.md').read()
i=r.index('## What I am unsure of')
r='''# Zone review r2, zone 158

F017 and F018 are fixed, nothing new, nothing open. Neither was a duplicate: they are about step lines, F014 and F015 about the tower outline and F016 about the shape of the platform.

In r0 I wrongly took the low steps of the ramps for smooth ground; those findings were withdrawn in r1. All stairs now have their lines on all six maps.

'''+r[i:]
open('out/report.md','w').write(r); json.load(open('out/review-delta.json')); print(r)
