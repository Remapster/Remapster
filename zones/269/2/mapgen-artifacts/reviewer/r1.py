import json
json.dump({"format":"remapster-review-delta/1",
"summary":"The teleport to Morimar Basalt Fields now has its name, small and pale, on bare paper beside its chamber. Nothing else on the map changed. No findings are open. Ra'Kaznar Inner Court stays without a name in I-6, as people only arrive there (N-02).",
"remarks":{},
"coverage":{
"E-8":"unchanged; west hall and the way down to the end chamber open, no lettering near it",
"F-8":"unchanged; ring rock and both tunnels clean",
"E-9":"Morimar Basalt Fields stands west of the end chamber, clear of its wall and between two horizontal grid lines; the chamber stays closed, with no arrow",
"F-9":"unchanged; the bend is open and clean"},
"new":[],
"changes":[{"id":"F003","status":"fixed","why":"teleport.morimar is on the map, type door, in two lines on bare paper about 8 px west of the chamber's wall. It reads as that chamber's name without a leader (N-10), and no line touches it. The only line through it is a vertical grid line, which N-05 allows for level text."}]},
open('out/review-delta.json','w'),indent=1,ensure_ascii=False)
p='out/report.md'; s=open(p).read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
r("# Review r0 for","# Review r1 for")
r("One new finding, medium, for the decorator: the teleport to Morimar Basalt Fields in E-9 has no name (N-02).","F003 is fixed: the teleport to Morimar Basalt Fields in E-9 has its name beside the chamber (N-02). No new findings, and none open.")
r("The chamber looks like a dead end, though a teleport leaves from it: raised.","The name beside the chamber now says where its teleport leads (F003, walked again in r1).")
open(p,'w').write(s)
