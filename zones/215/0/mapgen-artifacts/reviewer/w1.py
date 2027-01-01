import json
json.dump({"format":"remapster-review-delta/1",
"summary":"ledge-5 in F-8 shows again at full strength, from rock to rock, as on the original. Only the dark ground ways-west changed since r0, and only there. Nothing is open.",
"remarks":{},
"coverage":{
"E-7":"unchanged; hills closed, the dark ways reach the walls",
"F-7":"unchanged; wall-627 and the plain's edge still meet cleanly",
"G-7":"unchanged; chasm, bridge and tunnel mouths as on the original",
"E-8":"unchanged; wall-682 stands free with dark ground all round",
"F-8":"ledge-5 shows from wall-639 to wall-636, with the dark ground up to it on both sides and no pale strip",
"G-8":"unchanged; chasm and hills, no floor here but the plain's corner",
"E-9":"unchanged; outline and hills clean, the leader is the original's",
"F-9":"unchanged; hills closed, gas marks across their gaps",
"G-9":"unchanged; the plain's east edge and the tunnel mouth are clean"},
"new":[],
"changes":[{"id":"F006","status":"fixed","why":"Seen at zoom 12 beside the original: ledge-5 runs unbroken from wall-639 to wall-636 at full strength, and ways-west reaches it from both sides. The script that found it no longer lists it and lists no new line."}]},
open('out/review-delta.json','w'),indent=1)
p='out/report.md';t=open(p).read()
def r(a,b):
    global t
    assert a in t,a
    t=t.replace(a,b)
r("# Review r0, map","# Review r1, map")
i=t.index("One new finding, medium"); j=t.index("Nothing was walked in the game.")
t=t[:i]+"F006, raised in r0, is fixed too: in F-8 near (756,1031) the dark ground no longer covers the ledge line ledge-5, so the step of about 2 yalm there shows as a line. Only that spot changed since r0. There is no new finding and none is open.\n\n"+t[j:]
r("looks open, but there is a ledge. Raised.","closed by the ledge line ledge-5, which shows again (F006).")
open(p,'w').write(t)
