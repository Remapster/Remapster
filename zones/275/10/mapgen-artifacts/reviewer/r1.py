import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The east hall's south corridor is now closed at the door that leads nowhere, and nothing else moved. The halls and corridors match the data, the walls join, and all five ways to the other maps are open. Only the ragged shade changes on the ramps are left, for compose."
d['new']=[]
d['changes']=[
{"id":"F001","status":"fixed","why":"A straight wall closes the corridor from 1267,1173 to 1285,1173, both corners join, and nothing is drawn past it."},
{"id":"F002","status":"open","why":"compose draws the same lobed edges as before at 1403,992, 1147,992 and 1276,1120; F-7 and F-9 did not change either."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
