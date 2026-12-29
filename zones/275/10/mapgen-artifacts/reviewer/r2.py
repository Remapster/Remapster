import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The east hall's south corridor is open at its door again and fades out like the other ways, as the zone review asked, so that it matches the other maps with this door. Nothing else moved: halls and corridors match the data and the walls join. Only the ragged shade changes on the ramps are left, for compose."
d['new']=[]
d['changes']=[
{"id":"F003","status":"fixed","why":"The end is open from 1267,1173 to 1285,1173, the corridor's whole width, and floor-11 runs on 32 px and fades without a seam. This takes the place of F001: its fault, a hard cut that did not fade, does not come back."},
{"id":"F002","status":"open","why":"compose draws the same lobed edges as before at 1403,992, 1147,992 and 1276,1120; F-7 and F-9 did not change either."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
